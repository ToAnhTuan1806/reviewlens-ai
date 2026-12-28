"""Shared minimal text preprocessing utilities for Vietnamese reviews."""

import re

_WHITESPACE_RE = re.compile(r"\s+")


def normalize_whitespace(text: str) -> str:
    return _WHITESPACE_RE.sub(" ", text).strip()


def tokenize_vietnamese(text: str) -> str:
    """Word-segment Vietnamese text using underthesea (returns space/underscore tokens)."""
    from underthesea import word_tokenize

    cleaned = normalize_whitespace(text)
    if not cleaned:
        return ""
    return str(word_tokenize(cleaned, format="text"))
