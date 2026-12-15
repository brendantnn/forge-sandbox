"""Trusted acceptance suite v1. Candidate code cannot edit this mounted directory."""

import importlib.util
import io
import json
import sys
import unittest
from pathlib import Path

EXPECTED = json.loads(Path("/checks/expected.json").read_text())
spec = importlib.util.spec_from_file_location("candidate_incidents", "/candidate/incidents.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class IncidentAcceptance(unittest.TestCase):
    def test_default_preserved(self):
        self.assertEqual(module.list_incidents(), EXPECTED)

    def test_result_is_new_list(self):
        result = module.list_incidents()
        self.assertIsNot(result, module.INCIDENTS)
        result.clear()
        self.assertEqual(module.list_incidents(), EXPECTED)

    def test_open_filter(self):
        self.assertEqual(
            module.list_incidents(status="open"),
            [item for item in EXPECTED if item["status"] == "open"],
        )

    def test_resolved_filter(self):
        self.assertEqual(
            module.list_incidents(status="resolved"),
            [item for item in EXPECTED if item["status"] == "resolved"],
        )

    def test_case_insensitive(self):
        for status in ["OPEN", "Open", "RESOLVED", "Resolved"]:
            with self.subTest(status=status):
                self.assertEqual(
                    module.list_incidents(status=status),
                    [item for item in EXPECTED if item["status"] == status.lower()],
                )

    def test_unsupported_status(self):
        for status in ["pending", "closed", "", "unknown", " open ", "resolved "]:
            with self.subTest(status=status):
                with self.assertRaises(ValueError):
                    module.list_incidents(status=status)

    def test_seed_preserved(self):
        self.assertEqual(module.INCIDENTS, EXPECTED)

    def test_filter_does_not_mutate_source(self):
        module.list_incidents(status="open")
        module.list_incidents(status="resolved")
        self.assertEqual(module.list_incidents(), EXPECTED)
        self.assertEqual(module.INCIDENTS, EXPECTED)


if __name__ == "__main__":
    output = io.StringIO()
    result = unittest.TextTestRunner(stream=output, verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(IncidentAcceptance)
    )
    print(
        json.dumps(
            {
                "tests_run": result.testsRun,
                "failures": len(result.failures),
                "errors": len(result.errors),
                "skipped": len(result.skipped),
                "output": output.getvalue()[:12000],
            }
        )
    )
    sys.exit(0 if result.wasSuccessful() else 1)
