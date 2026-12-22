"""Late fees on unpaid invoices: a flat fee after a grace period, plus daily interest."""

from __future__ import annotations

from ledger.currency import round_half_even

GRACE_DAYS = 14
FLAT_FEE = 500  # $5.00
DAILY_RATE_BASIS_POINTS = 5  # 0.05% a day


def late_fee(balance: int, days_overdue: int) -> int:
    """The fee owed on `balance` minor units that are `days_overdue` days late.

    Nothing is owed inside the grace period. After it, a flat fee plus simple daily
    interest on the balance for each day past the grace period, rounded half to even.
    """
    if balance <= 0 or days_overdue <= GRACE_DAYS:
        return 0
    chargeable_days = days_overdue - GRACE_DAYS
    interest = round_half_even(balance * DAILY_RATE_BASIS_POINTS * chargeable_days, 10_000)
    return FLAT_FEE + interest
