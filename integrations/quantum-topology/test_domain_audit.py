import unittest
from domain_audit import check

HEADER = "no,lean_name,axioms\n"
ROW = '1,Demo.proof,"propext, Classical.choice, Quot.sound"\n'
LOG = "'Demo.proof' depends on axioms: [propext, Classical.choice, Quot.sound]\n"


class DomainAuditTests(unittest.TestCase):
    def test_success(self):
        self.assertEqual(check(HEADER + ROW, "Demo.proof", LOG)["status"], "PASS")

    def test_no_row(self):
        with self.assertRaisesRegex(ValueError, "one catalogue"):
            check(HEADER, "Demo.proof", LOG)

    def test_duplicate_rows(self):
        with self.assertRaisesRegex(ValueError, "one catalogue"):
            check(HEADER + ROW + ROW, "Demo.proof", LOG)

    def test_sorry_in_catalogue(self):
        with self.assertRaisesRegex(ValueError, "nonallowed"):
            check(HEADER + '1,Demo.proof,"sorryAx"\n', "Demo.proof", LOG)

    def test_sorry_in_output(self):
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            check(HEADER + ROW, "Demo.proof", LOG.replace("Quot.sound", "sorryAx"))

    def test_missing_axiom(self):
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            check(HEADER + ROW, "Demo.proof", LOG.replace(", Quot.sound", ""))

    def test_duplicate_axiom_in_catalogue(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            check(HEADER + '1,Demo.proof,"propext, propext"\n', "Demo.proof", LOG)


if __name__ == "__main__":
    unittest.main(verbosity=2)
