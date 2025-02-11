# LOS Platform

Loan origination system (LOS) for small-business lenders. Handles intake, eligibility,
credit decisioning (via Scienaptic), bank data (via Plaid), cash flow analysis and
underwriting pipelines.

## Layout

| Path | What it does |
|---|---|
| `los/models/` | Core data model: `Application`, `Contact` (borrowers, co-borrowers) |
| `los/integrations/scienaptic/` | Scienaptic credit decisioning client and response mapper |
| `los/integrations/plaid/` | Plaid bank-link and transaction pulls |
| `los/documents/` | Borrower document uploads |
| `los/cashflow/` | Cash flow analysis and summary used in underwriting |
| `los/pipelines/` | Pipeline list views (columns shown per pipeline / queue) |
| `docs/` | Internal engineering docs |

See `docs/` for integration notes and the support definition of done.
