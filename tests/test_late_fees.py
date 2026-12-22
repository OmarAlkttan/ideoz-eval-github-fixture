from ledger.currency import round_half_even
from ledger.late_fees import FLAT_FEE, late_fee


def test_nothing_is_owed_inside_the_grace_period():
    assert late_fee(10_000, 14) == 0


def test_a_flat_fee_and_daily_interest_after_it():
    # 10 days past grace on $100.00: 10,000 * 5bp * 10 = 50 cents of interest.
    assert late_fee(10_000, 24) == FLAT_FEE + 50


def test_ties_round_to_even():
    assert round_half_even(5, 2) == 2
    assert round_half_even(7, 2) == 4
