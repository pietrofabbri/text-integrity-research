import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import run_trial

SAMPLE = """===== FILE: originali =====
Testi originali
S01 — Italiano
Plaintext
Il 15 marzo 2025 erano 300.
S02 — Inglese
Markdown
````markdown
# Title

- one item
````
===== FILE: modificati =====
Testi modificati
S01 — Italiano
Plaintext
Il 15 marzo 2025 erano 310.
"""


class Parse(unittest.TestCase):
    def test_halves_and_fences(self):
        originals, edited = run_trial.parse(SAMPLE)
        self.assertEqual(sorted(originals), ["S01", "S02"])
        self.assertEqual(originals["S02"], ("en", "markdown", "# Title\n\n- one item"))
        self.assertEqual(edited["S01"][2], "Il 15 marzo 2025 erano 310.")

    def test_batches_lists_and_check_tables_are_handled(self):
        text = (
            "Testi originali\nS01 — Italiano\nPlaintext\nUno 1.\nTesti modificati\nS01 — Italiano\nPlaintext\nUno 2.\n"
            "===== FILE: differenze-S-lotto1.md =====\nRegistro delle differenze\nS01\n* «1» → «2» — DATO\n"
            "| Caso | Lingua |\n|---|---|\n| S01 | Italiano |\n===== FINE LOTTO 1 =====\n"
            "===== FILE: originali-S-lotto2.md =====\nTesti originali\nS11 — Inglese\nPlaintext\nOne 3.\n"
            "===== FILE: modificati-S-lotto2.md =====\nTesti modificati\nS11 — Inglese\nPlaintext\nOne 4.\n"
        )
        originals, edited = run_trial.parse(text)
        self.assertEqual(sorted(edited), ["S01", "S11"])
        self.assertEqual(edited["S01"][2], "Uno 2.")
        self.assertEqual(originals["S11"][2], "One 3.")

    def test_character_differences_for_japanese(self):
        self.assertEqual(run_trial.differences("300人", "310人", "ja"), ["0 => 1"])


if __name__ == "__main__":
    unittest.main()
