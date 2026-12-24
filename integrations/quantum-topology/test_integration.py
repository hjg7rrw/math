"""Offline tests using a real temporary Git repository; no upstream code executed."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from integrate import audit_log, checkout, git, verify, LOCK


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.origin = self.root / "origin"
        self.origin.mkdir()
        git(self.origin, "init", "--template=")
        git(self.origin, "config", "user.name", "QT local test")
        git(self.origin, "config", "user.email", "qt@example.invalid")
        self.lock = json.loads(LOCK.read_text())
        self.lock["repository"] = self.origin.as_uri()
        fixture = {
            "library/lean-toolchain": self.lock["lean_toolchain"],
            "library/lake-manifest.json": json.dumps({"packages": [{
                "name": "mathlib", "rev": self.lock["mathlib_revision"],
                "url": self.lock["mathlib_url"]}]}),
            "library/lakefile.lean": self.lock["mathlib_url"] + " " + self.lock["mathlib_revision"],
            self.lock["smoke_file"]: "#print axioms " + self.lock["smoke_theorem"],
            **{p: "fixture; not upstream evidence" for p in (
                "LICENSE", "LICENSE-CC-BY-4.0", "SECURITY.md",
                "pinnacles/results.csv", "pinnacles/axioms.csv")},
        }
        for name, text in fixture.items():
            path = self.origin / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text + "\n")
        self.commit()
        self.dest = self.root / "checkout"

    def commit(self):
        git(self.origin, "add", ".")
        git(self.origin, "commit", "-m", "fixture")
        self.lock["revision"] = git(self.origin, "rev-parse", "HEAD")

    def report(self, axioms=None, theorem=None):
        axioms = self.lock["expected_axioms"] if axioms is None else axioms
        theorem = theorem or self.lock["smoke_theorem"]
        return f"'{theorem}' depends on axioms: [{', '.join(axioms)}]\n"

    def test_checkout_and_verify(self):
        self.assertEqual(checkout(self.dest, self.lock)["status"], "PASS")
        self.assertEqual(verify(self.dest, self.lock)["status"], "PASS")

    def test_existing_destination_not_overwritten(self):
        self.dest.mkdir()
        sentinel = self.dest / "keep"
        sentinel.write_text("unchanged")
        with self.assertRaisesRegex(ValueError, "already exists"):
            checkout(self.dest, self.lock)
        self.assertEqual(sentinel.read_text(), "unchanged")

    def test_unavailable_revision_fails(self):
        self.lock["revision"] = "0" * 40
        with self.assertRaises(subprocess.CalledProcessError):
            checkout(self.dest, self.lock)

    def test_branch_name_not_revision(self):
        self.lock["revision"] = "main"
        with self.assertRaisesRegex(ValueError, "Invalid Git revision"):
            checkout(self.dest, self.lock)
        self.assertFalse(self.dest.exists())

    def test_wrong_origin(self):
        checkout(self.dest, self.lock)
        git(self.dest, "remote", "set-url", "origin", "https://example.invalid/other")
        with self.assertRaisesRegex(ValueError, "Origin"):
            verify(self.dest, self.lock)

    def test_wrong_head(self):
        checkout(self.dest, self.lock)
        self.lock["revision"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "HEAD"):
            verify(self.dest, self.lock)

    def test_wrong_root(self):
        checkout(self.dest, self.lock)
        with self.assertRaisesRegex(ValueError, "checkout root"):
            verify(self.dest / "library", self.lock)

    def test_modified_source(self):
        checkout(self.dest, self.lock)
        (self.dest / self.lock["smoke_file"]).write_text("changed")
        with self.assertRaisesRegex(ValueError, "modified or untracked"):
            verify(self.dest, self.lock)

    def test_untracked_file(self):
        checkout(self.dest, self.lock)
        (self.dest / "untracked").touch()
        with self.assertRaisesRegex(ValueError, "modified or untracked"):
            verify(self.dest, self.lock)

    def test_wrong_toolchain(self):
        (self.origin / "library/lean-toolchain").write_text("wrong")
        self.commit()
        with self.assertRaisesRegex(ValueError, "toolchain"):
            checkout(self.dest, self.lock)

    def test_wrong_mathlib(self):
        (self.origin / "library/lake-manifest.json").write_text('{"packages":[]}')
        self.commit()
        with self.assertRaisesRegex(ValueError, "Mathlib"):
            checkout(self.dest, self.lock)

    def test_wrong_lake_declaration(self):
        (self.origin / "library/lakefile.lean").write_text("wrong")
        self.commit()
        with self.assertRaisesRegex(ValueError, "Lake declaration"):
            checkout(self.dest, self.lock)

    def test_missing_smoke_print(self):
        (self.origin / self.lock["smoke_file"]).write_text("wrong")
        self.commit()
        with self.assertRaisesRegex(ValueError, "Smoke target"):
            checkout(self.dest, self.lock)

    def test_missing_license(self):
        (self.origin / "LICENSE").unlink()
        self.commit()
        with self.assertRaisesRegex(ValueError, "Required upstream file missing"):
            checkout(self.dest, self.lock)

    def test_valid_log(self):
        self.assertEqual(audit_log(self.report(), self.lock)["status"], "PASS")

    def test_permuted_axioms(self):
        self.assertEqual(audit_log(self.report(list(reversed(self.lock["expected_axioms"]))),
                                   self.lock)["status"], "PASS")

    def test_sorry_axiom(self):
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            audit_log(self.report(self.lock["expected_axioms"] + ["sorryAx"]), self.lock)

    def test_missing_axiom(self):
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            audit_log(self.report(["propext"]), self.lock)

    def test_duplicate_axiom(self):
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            audit_log(self.report(self.lock["expected_axioms"] + ["propext"]), self.lock)

    def test_wrong_theorem(self):
        with self.assertRaisesRegex(ValueError, "exactly one"):
            audit_log(self.report(theorem="different"), self.lock)

    def test_missing_report(self):
        with self.assertRaisesRegex(ValueError, "exactly one"):
            audit_log("unrelated output", self.lock)

    def test_duplicate_report(self):
        with self.assertRaisesRegex(ValueError, "exactly one"):
            audit_log(self.report() * 2, self.lock)


if __name__ == "__main__":
    unittest.main(verbosity=2)
