#!/usr/bin/env python3
import json
import subprocess
import sys
import unittest
from pathlib import Path
from analyze import analyze, compare_numbers, compare_style, words


class AnalyzerTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(analyze("", "en")["word_count"], 0)
        self.assertIsNone(analyze("", "en")["english_reading_ease_approx"])

    def test_arabic(self):
        report = analyze("مرحباً! كيف حالك؟\n\nهذا نص عربي.", "ar")
        self.assertEqual(report["word_count"], 6)
        self.assertEqual(report["paragraph_count"], 2)
        self.assertEqual(report["punctuation_counts"]["؟"], 1)
        self.assertIsNone(report["english_reading_ease_approx"])

    def test_repetition(self):
        self.assertTrue(analyze("One two three. " * 4, "en")["repeated_trigram_counts"])

    def test_readability_language(self):
        phrase = "A clear sentence can help readers follow an idea. "
        self.assertIsNotNone(analyze(phrase * 8, "en")["english_reading_ease_approx"])
        self.assertIsNone(analyze(phrase * 8 + "أهلاً", "en")["english_reading_ease_approx"])

    def test_numbers(self):
        res = compare_numbers("Paid AED ١٢٠٫٥٠, 15%.", "Paid AED 120.50, 20%.")
        self.assertEqual(res["removed_numeric_tokens"], {"15%": 1})
        self.assertEqual(res["added_numeric_tokens"], {"20%": 1})

    def test_short_profile(self):
        self.assertFalse(compare_style(analyze("Hello.", "en"), analyze("Hi.", "en"))["comparable"])

    def test_unicode(self):
        self.assertEqual(words("café مُرَحَّبًا"), ["café", "مرحبا"])

    def test_placeholder(self):
        self.assertTrue(any("placeholder" in f for f in analyze("[insert name]", "en")["flags"]))

    def test_cli(self):
        proc = subprocess.run([sys.executable, str(Path(__file__).with_name("analyze.py")), "--language", "ar"],
                              input="مرحباً بالعالم".encode(), capture_output=True, check=True)
        self.assertEqual(json.loads(proc.stdout)["metrics"]["word_count"], 2)


if __name__ == "__main__":
    unittest.main()
