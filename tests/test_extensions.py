import unittest
from pathlib import Path

from snardoctor.config import Contract
from snardoctor.extensions import run_extensions
from snardoctor.model import Result, Status


class ExtensionTests(unittest.TestCase):
    def test_explicit_check(self):
        result = Result("custom.test", "example", Status.PASS, "ok")
        self.assertEqual(run_extensions(Path.cwd(), Contract(), [lambda root, config: result]), [result])

    def test_errors_do_not_disclose_exception_data(self):
        def check(root, config):
            raise ValueError("secret token")
        result = run_extensions(Path.cwd(), Contract(), [check])[0]
        self.assertEqual(result.status, Status.FAIL)
        self.assertNotIn("secret token", result.message)
