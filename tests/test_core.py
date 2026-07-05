"""Unit tests for wordsmith.core."""

import unittest

from wordsmith import (
    count_vowels,
    initials,
    is_palindrome,
    reverse_words,
    slugify,
    snake_case,
    title_case,
    squeeze_spaces,
    swap_case,
    truncate,
    word_count,
)


class SlugifyTest(unittest.TestCase):
    def test_basic_sentence(self) -> None:
        self.assertEqual("hello-world", slugify("Hello, World!"))

    def test_collapses_separator_runs(self) -> None:
        self.assertEqual("a-b-c", slugify("a  --  b __ c"))

    def test_strips_edge_separators(self) -> None:
        self.assertEqual("edge", slugify("  ...edge!!!  "))

    def test_empty_string(self) -> None:
        self.assertEqual("", slugify(""))


class SnakeCaseTest(unittest.TestCase):
    def test_basic_sentence(self) -> None:
        self.assertEqual("hello_world", snake_case("Hello, World!"))

    def test_collapses_separator_runs(self) -> None:
        self.assertEqual("a_b_c", snake_case("a  --  b -- c"))

    def test_strips_edge_separators(self) -> None:
        self.assertEqual("edge", snake_case("  ...edge!!!  "))

    def test_empty_string(self) -> None:
        self.assertEqual("", snake_case(""))


class InitialsTest(unittest.TestCase):
    def test_two_words(self) -> None:
        self.assertEqual("AL", initials("ada lovelace"))

    def test_empty_string(self) -> None:
        self.assertEqual("", initials(""))


class ReverseWordsTest(unittest.TestCase):
    def test_reverses_word_order(self) -> None:
        self.assertEqual("world hello", reverse_words("hello world"))

    def test_single_word_unchanged(self) -> None:
        self.assertEqual("solo", reverse_words("solo"))


class TruncateTest(unittest.TestCase):
    def test_short_text_unchanged(self) -> None:
        self.assertEqual("short", truncate("short", 10))

    def test_truncates_on_word_boundary(self) -> None:
        self.assertEqual("lorem…", truncate("lorem ipsum dolor", 12))

    def test_exact_limit_unchanged(self) -> None:
        self.assertEqual("abcde", truncate("abcde", 5))

    def test_limit_below_ellipsis_rejected(self) -> None:
        with self.assertRaises(ValueError):
            truncate("anything", 0)


class WordCountTest(unittest.TestCase):
    def test_counts_words(self) -> None:
        self.assertEqual(3, word_count("one two three"))

    def test_ignores_extra_whitespace(self) -> None:
        self.assertEqual(2, word_count("  a \n b  "))

    def test_empty_string(self) -> None:
        self.assertEqual(0, word_count(""))


if __name__ == "__main__":
    unittest.main()


class CountVowelsTest(unittest.TestCase):
    def test_counts_vowels_case_insensitive(self) -> None:
        self.assertEqual(count_vowels("Abizor"), 3)

    def test_empty_text_has_no_vowels(self) -> None:
        self.assertEqual(count_vowels(""), 0)


class IsPalindromeTest(unittest.TestCase):
    def test_plain_palindrome(self) -> None:
        self.assertTrue(is_palindrome("level"))

    def test_ignores_case_and_punctuation(self) -> None:
        self.assertTrue(is_palindrome("Never odd or even."))

    def test_rejects_non_palindrome(self) -> None:
        self.assertFalse(is_palindrome("abizor"))


class SwapCaseTest(unittest.TestCase):
    def test_inverts_case(self) -> None:
        self.assertEqual("aBIZOR", swap_case("Abizor"))

    def test_uncased_text_unchanged(self) -> None:
        self.assertEqual("123", swap_case("123"))


class SqueezeSpacesTest(unittest.TestCase):
    def test_collapses_runs_of_whitespace(self) -> None:
        self.assertEqual("a b c", squeeze_spaces("a \t b \n  c"))

    def test_strips_edges(self) -> None:
        self.assertEqual("word", squeeze_spaces("  word  "))


class TitleCaseTest(unittest.TestCase):
    def test_capitalizes_words(self) -> None:
        self.assertEqual("Hello World", title_case("hello world"))

    def test_normalizes_whitespace(self) -> None:
        self.assertEqual("A B", title_case(" a\t b "))
