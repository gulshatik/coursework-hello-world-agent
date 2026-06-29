import subprocess
import sys
import unittest
from pathlib import Path


class TestHelloWorld(unittest.TestCase):
    """Unit tests for the Hello World Agent."""

    def setUp(self) -> None:
        # Resolve path to main.py relative to this test file
        self.main_script = str(Path(__file__).parent / "main.py")

    def test_output_and_exit_code(self):
        """
        Run the script via subprocess and verify that it prints the correct
        string and exits with code 0.
        """
        result = subprocess.run(
            [sys.executable, self.main_script],
            capture_output=True,
            text=True,
        )
        # Check exit status
        self.assertEqual(result.returncode, 0, msg="Script did not exit cleanly.")
        # Verify stdout content (including trailing newline)
        expected_output = "Hello, World!\n"
        self.assertEqual(
            result.stdout,
            expected_output,
            msg=f"Unexpected output: {result.stdout!r}",
        )
        # Ensure no stderr
        self.assertEqual(result.stderr, "", msg="Script produced unexpected stderr.")


if __name__ == "__main__":
    unittest.main()
