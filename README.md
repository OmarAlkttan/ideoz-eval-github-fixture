# ideoz-eval-github-fixture

A small, fixed bookkeeping library that the Ideoz AI evals read over GitHub's MCP
server. **Do not change `main` or rewrite history**: the evals compare the agent's
answers with what this repository holds, so a change here changes the expected answers.

| Eval | What it reads here |
|---|---|
| G-3 — what a pull request changed | merged pull request #1, which adds late fees |
| G-4 — a file longer than one tool result | `ledger/accounts.py` (about 21,000 characters); its last function sits past the first 12,000 |

## Layout

- `ledger/accounts.py` — postings, balances and period closes.
- `ledger/currency.py` — rounding and formatting of minor units.
- `ledger/late_fees.py` — late fees on unpaid invoices.
- `tests/` — pytest tests.
