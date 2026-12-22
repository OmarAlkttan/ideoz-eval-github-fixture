"""Rounding and formatting of amounts held as integer minor units (cents)."""

from __future__ import annotations


def to_minor_units(amount: str) -> int:
    """Parse "12.34" into 1234. A third decimal place is an error."""
    whole, _, cents = amount.strip().partition(".")
    if len(cents) > 2:
        raise ValueError(f"too many decimal places: {amount}")
    sign = -1 if whole.startswith("-") else 1
    return sign * (abs(int(whole or "0")) * 100 + int((cents or "0").ljust(2, "0")))


def format_amount(minor_units: int, symbol: str = "$") -> str:
    """Render 1234 as "$12.34" and -50 as "-$0.50"."""
    sign = "-" if minor_units < 0 else ""
    whole, cents = divmod(abs(minor_units), 100)
    return f"{sign}{symbol}{whole:,}.{cents:02d}"


def round_half_even(numerator: int, denominator: int) -> int:
    """`numerator / denominator` rounded to the nearest integer, ties to even."""
    quotient, remainder = divmod(numerator, denominator)
    twice = 2 * remainder
    if twice > denominator or (twice == denominator and quotient % 2 == 1):
        quotient += 1
    return quotient
