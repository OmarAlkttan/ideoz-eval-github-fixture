from ledger.accounts import Entry, Posting, open_account, reconcile_quarter_end_ledger


def test_reconciliation_moves_the_difference_to_suspense():
    ledger = {"accounts": {}, "entries": []}
    open_account(ledger, "cash", "asset")
    ledger["entries"].append(Entry("e1", "2026-03-01", [Posting("cash", debit=10_000)]))

    result = reconcile_quarter_end_ledger(ledger, bank_balance=10_250)

    assert result == {"book": 10_000, "bank": 10_250, "difference": 250}
    assert ledger["entries"][-1].entry_id == "quarter-end-reconciliation"
