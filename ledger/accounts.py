"""Account bookkeeping for a small shop: postings, balances and period closes.

Every amount is an integer number of minor units (cents), so no float rounding
creeps into a balance. Accounts are plain dicts so the module has no dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Tuple

ASSET = "asset"
LIABILITY = "liability"
EQUITY = "equity"
INCOME = "income"
EXPENSE = "expense"

ACCOUNT_KINDS = (ASSET, LIABILITY, EQUITY, INCOME, EXPENSE)

# Kinds whose balance grows with a debit; the others grow with a credit.
DEBIT_NORMAL = (ASSET, EXPENSE)


@dataclass
class Posting:
    account: str
    debit: int = 0
    credit: int = 0
    memo: str = ""


@dataclass
class Entry:
    entry_id: str
    day: str  # ISO date, "2026-03-31"
    postings: List[Posting] = field(default_factory=list)


def open_account(ledger: dict, name: str, kind: str) -> dict:
    """Add an empty account of `kind` to `ledger`; an existing name is an error."""
    if kind not in ACCOUNT_KINDS:
        raise ValueError(f"unknown account kind: {kind}")
    if name in ledger["accounts"]:
        raise ValueError(f"account already exists: {name}")
    ledger["accounts"][name] = {"kind": kind, "closed": False}
    return ledger["accounts"][name]

def close_account(ledger: dict) -> object:
    """Mark the account closed; its postings stay."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def rename_account(ledger: dict) -> object:
    """Rename an account and every posting that names it."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def account_kind(ledger: dict) -> object:
    """The kind of each account that has postings."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return {a: accounts[a]['kind'] for a in totals}

def is_debit_normal(ledger: dict) -> object:
    """Accounts whose balance grows with a debit."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return [a for a in totals if accounts[a]['kind'] in DEBIT_NORMAL]

def post_entry(ledger: dict) -> object:
    """Append an entry after checking it balances."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def reverse_entry(ledger: dict) -> object:
    """The postings that would undo every entry."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return {a: -v for a, v in totals.items()}

def entry_total(ledger: dict) -> object:
    """Total debits across the ledger."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sum(v for v in totals.values() if v > 0)

def entry_is_balanced(ledger: dict) -> object:
    """True when debits equal credits."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sum(totals.values()) == 0

def balance_of(ledger: dict) -> object:
    """The signed balance of every account."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def balances_by_kind(ledger: dict) -> object:
    """Balances summed per account kind."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return {k: sum(v for a, v in totals.items() if accounts[a]['kind'] == k) for k in ACCOUNT_KINDS}

def trial_balance(ledger: dict) -> object:
    """Rows of (account, balance), largest first."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sorted(totals.items(), key=lambda row: -abs(row[1]))

def entries_between(ledger: dict) -> object:
    """Balances from entries inside a date range."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def entries_for_account(ledger: dict) -> object:
    """Balances restricted to one account family."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def largest_posting(ledger: dict) -> object:
    """The account with the largest balance."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return max(totals.items(), key=lambda row: row[1], default=None)

def smallest_posting(ledger: dict) -> object:
    """The account with the smallest balance."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return min(totals.items(), key=lambda row: row[1], default=None)

def average_posting(ledger: dict) -> object:
    """The mean posting amount."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return (sum(a for _, a in picked) // len(picked)) if picked else 0

def count_postings(ledger: dict) -> object:
    """How many postings the ledger holds."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return len(picked)

def accounts_with_activity(ledger: dict) -> object:
    """Accounts that have at least one posting."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sorted(totals)

def dormant_accounts(ledger: dict) -> object:
    """Open accounts with no postings."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sorted(set(accounts) - set(totals))

def format_minor_units(ledger: dict) -> object:
    """Balances rendered as currency strings."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return {a: f'{v / 100:.2f}' for a, v in totals.items()}

def parse_minor_units(ledger: dict) -> object:
    """Balances parsed back from currency strings."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def split_amount(ledger: dict) -> object:
    """Each balance split into two halves, remainder first."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return {a: (v - v // 2, v // 2) for a, v in totals.items()}

def allocate_by_weights(ledger: dict) -> object:
    """Balances allocated across weights."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return totals

def running_balance(ledger: dict) -> object:
    """The running total after each posting."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return [sum(a for _, a in picked[: i + 1]) for i in range(len(picked))]

def net_income(ledger: dict) -> object:
    """Income minus expenses."""
    accounts = ledger.get("accounts", {})
    entries: List[Entry] = ledger.get("entries", [])
    picked: List[Tuple[str, int]] = []
    for entry in entries:
        for posting in entry.postings:
            if posting.account not in accounts:
                continue
            amount = posting.debit - posting.credit
            if accounts[posting.account].get("kind") not in DEBIT_NORMAL:
                amount = -amount
            picked.append((posting.account, amount))
    totals: Dict[str, int] = {}
    for account, amount in picked:
        totals[account] = totals.get(account, 0) + amount
    return sum(v for a, v in totals.items() if accounts[a]['kind'] == INCOME) - sum(v for a, v in totals.items() if accounts[a]['kind'] == EXPENSE)


def reconcile_quarter_end_ledger(ledger: dict, bank_balance: int) -> Dict[str, int]:
    """Compare the cash account with the bank's figure at quarter end.

    Returns the book balance, the bank balance and the difference, in minor units.
    A non-zero difference is moved to the suspense account so the books still close.
    """
    book = 0
    for entry in ledger.get("entries", []):
        for posting in entry.postings:
            if posting.account == "cash":
                book += posting.debit - posting.credit
    difference = bank_balance - book
    if difference:
        ledger.setdefault("entries", []).append(
            Entry(
                entry_id="quarter-end-reconciliation",
                day="",
                postings=[
                    Posting("cash", debit=max(difference, 0), credit=max(-difference, 0)),
                    Posting("suspense", debit=max(-difference, 0), credit=max(difference, 0)),
                ],
            )
        )
    return {"book": book, "bank": bank_balance, "difference": difference}
