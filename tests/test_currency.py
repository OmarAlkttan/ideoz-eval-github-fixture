from ledger.currency import format_amount, to_minor_units


def test_round_trip():
    assert to_minor_units("12.34") == 1234
    assert format_amount(1234) == "$12.34"
    assert format_amount(-50) == "-$0.50"
