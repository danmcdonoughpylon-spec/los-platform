"""Cash flow analysis used in underwriting.

Today a Cashflow record captures the main Borrower only. Co-borrowers on the
application (los/models/contact.py) are not included in the cash flow or the
summary.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Cashflow:
    application_id: str
    borrower_contact_id: str
    gross_revenue: float
    operating_expenses: float
    existing_debt_service: float
    personal_income: Optional[float] = None
    personal_expenses: Optional[float] = None

    @property
    def net_operating_income(self) -> float:
        return self.gross_revenue - self.operating_expenses


def cashflow_summary(cf: Cashflow, proposed_debt_service: float) -> dict:
    """Summary consumed by the underwriting screen."""
    total_debt = cf.existing_debt_service + proposed_debt_service
    dscr = cf.net_operating_income / total_debt if total_debt else None
    return {
        "application_id": cf.application_id,
        "noi": cf.net_operating_income,
        "total_debt_service": total_debt,
        "dscr": round(dscr, 2) if dscr is not None else None,
    }
