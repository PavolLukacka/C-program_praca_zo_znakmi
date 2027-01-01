import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUPS = (
    "samohlasok",
    "spoluhlasok",
    "cisel",
    "interpunkcnych znamienok",
    "inych znamienok",
    "medzier",
)


def counts(output):
    result = {}
    for group in GROUPS:
        match = re.search(r"Pocet " + group + r": (\d+)", output)
        if match is None:
            raise AssertionError("missing count for " + group)
        result[group] = int(match.group(1))
    return result


class ZnakyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.binary = Path(cls.tempdir.name) / "znaky"
        compile_result = subprocess.run(
            ["gcc", "-Wall", "-Wextra", str(ROOT / "main.c"), "-o", str(cls.binary)],
            capture_output=True,
            text=True,
        )
        if compile_result.returncode != 0 or compile_result.stderr.strip():
            cls.tearDownClass()
            raise AssertionError(
                "compilation failed:\n"
                + compile_result.stdout
                + compile_result.stderr
            )

    @classmethod
    def tearDownClass(cls):
        cls.tempdir.cleanup()

    def run_program(self, data):
        result = subprocess.run(
            [str(self.binary)],
            input=data,
            capture_output=True,
            check=True,
        )
        return result.stdout.decode("latin-1")

    def assert_counts(self, data, expected):
        output = self.run_program(data)
        self.assertEqual(counts(output), dict(zip(GROUPS, expected)), output)
        return output

    def test_empty_input(self):
        self.assert_counts(b"", (0, 0, 0, 0, 0, 0))

    def test_empty_line(self):
        self.assert_counts(b"\n", (0, 0, 0, 0, 0, 0))

    def test_exactly_20_characters(self):
        output = self.assert_counts(
            b"Ahoj, svet! 2026 #1x", (3, 6, 5, 2, 1, 3)
        )
        self.assertIn("Ahoj, svet! 2026 #1x", output)
        self.assertIn("zadane samohlasky su: 'A' , 'o' , 'e'", output)

    def test_longer_than_20_characters(self):
        output = self.assert_counts(
            b"Ahoj, svet! 2026 #1xIGNORED", (3, 6, 5, 2, 1, 3)
        )
        self.assertIn("Zadane znaky su: Ahoj, svet! 2026 #1x", output)

    def test_trailing_newline_is_not_counted(self):
        self.assert_counts(b"Ahoj\n", (2, 2, 0, 0, 0, 0))

    def test_non_ascii_bytes_are_ignored(self):
        self.assert_counts("aáb".encode("utf-8"), (1, 1, 0, 0, 0, 0))
        self.assert_counts(b"a\xff1", (1, 0, 1, 0, 0, 0))

    def test_all_groups(self):
        self.assert_counts(b"AaBb12.,! #", (2, 2, 2, 3, 1, 1))


if __name__ == "__main__":
    unittest.main()
