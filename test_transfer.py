"""Run with python3 -m unittest -v test_transfer from this directory."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from cpanel_transfer_check import main


class TransferTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "sample archive"
        self.path.write_bytes(b"abc")

    def run_check(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                return main([str(self.path), *args])
            except SystemExit as exc:
                return exc.code

    def test_known_sha256(self):
        self.assertEqual(self.run_check("--expect",
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"), 0)
        self.assertEqual(self.path.read_bytes(), b"abc")

    def test_wrong_digest(self):
        self.assertEqual(self.run_check("--expect", "0" * 64), 1)

    def test_archive_also_counts(self):
        for free, expected in [("7", 1), ("7.1", 0)]:
            self.assertEqual(self.run_check("--free", free, "--expanded", "6",
                                            "--reserve", "1"), expected)

    def test_invalid_input(self):
        for val in ["-1", "NaN", "inf", "abc"]:
            self.assertEqual(self.run_check("--free", val, "--expanded", "1",
                                            "--reserve", "0"), 2)
        self.assertEqual(self.run_check("--reserve", "2"), 2)
        self.assertEqual(self.run_check("--expect", "123"), 2)

    def test_empty_or_missing(self):
        self.path.write_bytes(b"")
        self.assertEqual(self.run_check(), 2)
        self.path.unlink()
        self.assertEqual(self.run_check(), 2)


if __name__ == "__main__":
    unittest.main()
