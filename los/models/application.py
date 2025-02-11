"""Core Application model.

An Application is the loan file. `application_id` is the primary key used to
tie together Scienaptic decisions, Plaid data, documents and pipeline views.
Every downstream lookup (pipelines, reporting, document matching) joins on it.
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Application:
    application_id: Optional[str]          # REQUIRED for matching; null breaks pipelines + reporting
    created_date: datetime
    status: str                            # e.g. "new", "eligibility", "review", "approved", "declined"
    stage: str                             # pipeline stage
    action: Optional[str] = None           # next action label shown in pipelines

    # Applicant
    individual_name: Optional[str] = None
    business_name: Optional[str] = None
    business_state: Optional[str] = None
    industry_general: Optional[str] = None
    product_type: Optional[str] = None
    special_program: Optional[str] = None
    referral_type: Optional[str] = None
    loan_amount: Optional[float] = None

    # People
    intake_rep: Optional[str] = None
    loan_consultant: Optional[str] = None
    underwriter: Optional[str] = None
    assigned_reviewer: Optional[str] = None  # drives per-reviewer "marked for review" queues

    # Credit
    fico_score: Optional[int] = None
    scienaptic_score: Optional[float] = None
    scienaptic_grade: Optional[str] = None

    # Stage history, used to compute cycle time
    stage_history: list = field(default_factory=list)  # [(stage, entered_at), ...]

    # NOTE: the following are NOT tracked today:
    #   - last activity date (no activity log on the application)
    #   - Plaid link / pull date (see los/integrations/plaid/client.py)
    #   - documents last uploaded date (see los/documents/uploads.py)

    def cycle_time_days(self) -> Optional[int]:
        """Days from created_date to the latest stage change. Derived, not stored."""
        if not self.stage_history:
            return None
        last = max(t for _, t in self.stage_history)
        return (last - self.created_date).days
