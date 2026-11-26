"""Core password and wordlist generation engine for Rpwlist."""

from __future__ import annotations

import itertools
import secrets
import string
from typing import Iterable

LEET_MAP = {
    "a": "@",
    "A": "@",
    "e": "3",
    "E": "3",
    "i": "1",
    "I": "1",
    "o": "0",
    "O": "0",
    "s": "$",
    "S": "$",
    "t": "7",
    "T": "7",
}

COMMON_AFFIXES = [
    "",
    "!",
    "@",
    "#",
    "$",
    "123",
    "1234",
    "12345",
    "01",
    "_admin",
    "admin",
    "2024",
    "2025",
    "2026",
]


def _validate_positive(name: str, value: int) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be a positive integer.")


def generate_random_passwords(
    length: int = 12,
    count: int = 10,
    include_special: bool = True,
) -> list[str]:
    """Generate cryptographically secure random passwords using secrets."""
    _validate_positive("length", length)
    _validate_positive("count", count)

    alphabet = string.ascii_letters + string.digits
    special_chars = "!@#$%^&*()-_=+[]{};:,.?/|"
    if include_special:
        alphabet += special_chars

    passwords: list[str] = []
    for _ in range(count):
        if include_special and length >= 4:
            # Ensure at least one character from each major category.
            required = [
                secrets.choice(string.ascii_lowercase),
                secrets.choice(string.ascii_uppercase),
                secrets.choice(string.digits),
                secrets.choice(special_chars),
            ]
            remaining = [secrets.choice(alphabet) for _ in range(length - len(required))]
            chars = required + remaining
            secrets.SystemRandom().shuffle(chars)
            passwords.append("".join(chars))
        else:
            passwords.append("".join(secrets.choice(alphabet) for _ in range(length)))
    return passwords


def _case_variations(word: str) -> set[str]:
    variations = {
        word,
        word.lower(),
        word.upper(),
        word.capitalize(),
        word.title(),
    }
    # Toggle-case style variation for short words to keep output reasonable.
    if len(word) <= 12:
        toggled = "".join(ch.upper() if i % 2 == 0 else ch.lower() for i, ch in enumerate(word.lower()))
        variations.add(toggled)
    return {v for v in variations if v}


def _leet_variations(word: str) -> set[str]:
    # Generate leetspeak by substituting mapped chars; cap combinations to avoid explosion.
    positions = [i for i, ch in enumerate(word) if ch in LEET_MAP]
    if not positions:
        return {word}

    variations: set[str] = set()
    # Limit combinatorial growth: include original, full replacement, and single-position replacements.
    variations.add(word)
    full = "".join(LEET_MAP.get(ch, ch) for ch in word)
    variations.add(full)
    for pos in positions:
        chars = list(word)
        chars[pos] = LEET_MAP[word[pos]]
        variations.add("".join(chars))

    # For small words, include all combinations.
    if len(positions) <= 4:
        for mask in range(1, 1 << len(positions)):
            chars = list(word)
            for bit, pos in enumerate(positions):
                if mask & (1 << bit):
                    chars[pos] = LEET_MAP[word[pos]]
            variations.add("".join(chars))
    return variations


def _normalize_items(items: Iterable[str]) -> list[str]:
    cleaned: list[str] = []
    seen: set[str] = set()
    for item in items:
        value = item.strip()
        if not value:
            continue
        if value not in seen:
            seen.add(value)
            cleaned.append(value)
    return cleaned


def generate_wordlist(
    keywords: list[str],
    years: list[str] | None = None,
    include_leet: bool = True,
) -> list[str]:
    """Generate a targeted penetration-testing wordlist."""
    keywords = _normalize_items(keywords)
    if not keywords:
        raise ValueError("At least one keyword is required for wordlist mode.")

    years = _normalize_items(years or [])
    affixes = list(dict.fromkeys(COMMON_AFFIXES + years + [f"@{y}" for y in years] + [f"{y}!" for y in years]))

    results: list[str] = []
    seen: set[str] = set()

    def add(value: str) -> None:
        if value and value not in seen:
            seen.add(value)
            results.append(value)

    for keyword in keywords:
        base_forms = _case_variations(keyword)
        expanded: set[str] = set(base_forms)
        if include_leet:
            for form in list(base_forms):
                expanded.update(_leet_variations(form))

        for form in sorted(expanded):
            add(form)
            for affix in affixes:
                if not affix:
                    continue
                add(f"{form}{affix}")
                add(f"{affix}{form}")

    # Also combine keyword pairs with common separators for targeted lists.
    separators = ["", "_", ".", "-", "@"]
    for left, right in itertools.permutations(keywords, 2):
        for sep in separators:
            combo = f"{left}{sep}{right}"
            for form in _case_variations(combo):
                add(form)
                if include_leet:
                    for leet_form in _leet_variations(form):
                        add(leet_form)
                        for year in years:
                            add(f"{leet_form}{year}")
                            add(f"{leet_form}@{year}")
            for year in years:
                add(f"{combo}{year}")

    return results
