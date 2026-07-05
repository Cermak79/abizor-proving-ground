"""Core string utilities for the wordsmith seed library."""

from __future__ import annotations

import re

_SLUG_STRIP = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    """Return a lowercase, hyphen-separated URL slug of ``text``."""
    lowered = text.lower()
    collapsed = _SLUG_STRIP.sub("-", lowered)
    return collapsed.strip("-")


def snake_case(text: str) -> str:
    """Return a lowercase, underscore-separated version of ``text``."""
    lowered = text.lower()
    collapsed = _SLUG_STRIP.sub("_", lowered)
    return collapsed.strip("_")


def reverse_words(text: str) -> str:
    """Return ``text`` with its whitespace-separated words in reverse order."""
    return " ".join(reversed(text.split()))


def truncate(text: str, limit: int, ellipsis: str = "…") -> str:
    """Truncate ``text`` to at most ``limit`` characters, ending on a word.

    The ellipsis counts toward the limit. Text shorter than the limit is
    returned unchanged.
    """
    if limit < len(ellipsis):
        raise ValueError("limit must be at least the ellipsis length")
    if len(text) <= limit:
        return text
    cut = text[: limit - len(ellipsis)]
    trimmed = cut.rsplit(" ", 1)[0] if " " in cut else cut
    return trimmed.rstrip() + ellipsis


def initials(text: str) -> str:
    """Return the uppercase first letters of the words in ``text``."""
    return "".join(word[0].upper() for word in text.split())


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def count_vowels(text: str) -> int:
    """Return the number of vowel characters in ``text``, case-insensitive."""
    return sum(1 for char in text.lower() if char in "aeiou")


def is_palindrome(text: str) -> bool:
    """Return whether ``text`` reads the same backward and forward."""
    normalized = _SLUG_STRIP.sub("", text.lower())
    return normalized == normalized[::-1]


def swap_case(text: str) -> str:
    """Return ``text`` with the case of each cased character inverted."""
    return text.swapcase()


def squeeze_spaces(text: str) -> str:
    """Return ``text`` with runs of whitespace collapsed to single spaces."""
    return " ".join(text.split())


def title_case(text: str) -> str:
    """Return ``text`` with each whitespace-separated word capitalized."""
    return " ".join(word.capitalize() for word in text.split())
