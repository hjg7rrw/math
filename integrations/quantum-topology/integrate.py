#!/usr/bin/env python3
"""Explicit, pinned checkout and preflight; never executes upstream Lean code."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

LOCK = Path(__file__).resolve().with_name("upstream.lock.json")


def git(directory, *args):
    return subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-C", str(directory), *args],
        check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout.strip()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(directory, lock):
    directory = directory.resolve()
    require(directory.is_dir(), "Checkout directory does not exist")
    require(Path(git(directory, "rev-parse", "--show-toplevel")).resolve() == directory,
            "Directory must be the Git checkout root")
    require(git(directory, "remote", "get-url", "origin") == lock["repository"],
            "Origin does not match pinned repository")
    require(git(directory, "rev-parse", "HEAD") == lock["revision"],
            "HEAD does not match pinned revision")
    require(not git(directory, "status", "--porcelain", "--untracked-files=all"),
            "Checkout has modified or untracked files")
    require((directory / "library/lean-toolchain").read_text().strip()
            == lock["lean_toolchain"], "Lean toolchain differs from lock")
    manifest = json.loads((directory / "library/lake-manifest.json").read_text())
    matches = [p for p in manifest["packages"] if p["name"] == "mathlib"]
    require(len(matches) == 1 and matches[0]["rev"] == lock["mathlib_revision"]
            and matches[0]["url"] == lock["mathlib_url"],
            "Mathlib manifest URL or revision differs from lock")
    lakefile = (directory / "library/lakefile.lean").read_text()
    require(lock["mathlib_url"] in lakefile and lock["mathlib_revision"] in lakefile,
            "Lake declaration differs from lock")
    source = (directory / lock["smoke_file"]).read_text()
    require("#print axioms " + lock["smoke_theorem"] in source,
            "Smoke target is not configured to print expected theorem axioms")
    for path in ("LICENSE", "LICENSE-CC-BY-4.0", "SECURITY.md",
                 "pinnacles/results.csv", "pinnacles/axioms.csv"):
        require((directory / path).is_file(), f"Required upstream file missing: {path}")
    return {"status": "PASS", "scope": "checkout and metadata only",
            "run_id": lock["run_id"], "revision": lock["revision"]}


def checkout(directory, lock):
    directory = directory.resolve()
    require(not directory.exists(), "Destination already exists; refusing overwrite")
    # Pin is mandatory; never fall back to a moving branch.
    require(re.fullmatch(r"[0-9a-f]{40}", lock["revision"]), "Invalid Git revision")
    directory.mkdir(parents=True)
    git(directory, "init", "--template=")
    git(directory, "remote", "add", "origin", lock["repository"])
    git(directory, "fetch", "--depth=1", "origin", lock["revision"])
    git(directory, "checkout", "--detach", "FETCH_HEAD")
    return verify(directory, lock)


def audit_log(text, lock):
    # A log is supporting evidence, not proof of an actual successful run.
    pattern = (r"(?m)^\s*'" + re.escape(lock["smoke_theorem"])
               + r"' depends on axioms:\s*\[([^\]]*)\]\s*$")
    matches = re.findall(pattern, text)
    require(len(matches) == 1, "Expected exactly one axiom report for smoke theorem")
    actual = [a.strip() for a in matches[0].split(",") if a.strip()]
    require(len(actual) == len(set(actual)) and set(actual) == set(lock["expected_axioms"]),
            "Unexpected or missing axioms: " + repr(actual))
    return {"status": "PASS", "scope": "log format and axiom allowlist only",
            "axioms": actual, "run_id": lock["run_id"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("checkout", "verify", "audit-log"))
    parser.add_argument("path", type=Path)
    args = parser.parse_args(argv)
    try:
        lock = json.loads(LOCK.read_text())
        if args.action == "audit-log":
            result = audit_log(args.path.read_text(), lock)
        else:
            result = (checkout if args.action == "checkout" else verify)(args.path, lock)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        detail = exc.stderr.strip() if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        print(json.dumps({"status": "FAIL", "error": detail}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
