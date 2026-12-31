"""Unit tests for the word-count utility."""
import unittest

from tools.word_count import count_words


class CountWordsTests(unittest.TestCase):
    def test_counts_whitespace_separated_words(self):
        self.assertEqual(count_words("one two\nthree"), 3)

    def test_empty_and_whitespace_only_text(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words("  \n\t "), 0)

    def test_punctuation_stays_attached_to_words(self):
        self.assertEqual(count_words("hello, world!"), 2)


if __name__ == "__main__":
    unittest.main()
