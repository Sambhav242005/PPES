import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_title.py"
PROBES = {
    "feat: add search": 0,
    "fix(auth): reject expired tokens": 0,
    "feat(api)!: remove compatibility route": 0,
    "perf(inference): reduce allocations": 0,
    "revert: restore the previous contract": 0,
    "research(eval): compare baselines": 0,
    "feature: add search": 1,
    "fix search": 1,
    "fix: ": 1,
    "fix(): reject expired tokens": 1,
    "fix: first line\nsecond line": 1,
}


class TitleTests(unittest.TestCase):
    def test_title_contract(self):
        for title, expected in PROBES.items():
            with self.subTest(title=title):
                result = subprocess.run([sys.executable, str(SCRIPT), title], capture_output=True)
                self.assertEqual(result.returncode, expected, result.stdout)


if __name__ == "__main__":
    unittest.main()
