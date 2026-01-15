# Cash flow

`los/cashflow/cashflow.py` builds the cash flow and DSCR summary for the main
Borrower. Co-borrowers and guarantors are stored as `Contact` records with an
`ownership_pct` and `address`, but are not part of the cash flow today.
