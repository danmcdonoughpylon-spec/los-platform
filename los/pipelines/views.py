"""Pipeline list views.

Columns are configured here in code. Lenders cannot add, remove or reorder
columns themselves; any change is a code change + deploy.

Reviewer queues ("<Name> - marked for review") are not separate pipelines:
they are the `intake_marked_for_review` pipeline filtered by
Application.assigned_reviewer, so they share its column set.
"""

STANDARD_PIPELINE = [
    "action",
    "status",
    "created_date",
    "application_id",
    "business_name",
    "business_state",
    "intake_rep",
    "loan_consultant",
    "underwriter",
    "special_program",
    "loan_amount",
    "stage",
]

INTAKE_COLUMNS = [
    "action",
    "status",
    "created_date",
    "application_id",
    "business_name",
    "intake_rep",
    "loan_amount",
]

PIPELINE_VIEWS = {
    "standard": STANDARD_PIPELINE,
    "intake_new_entered": INTAKE_COLUMNS,
    "intake_eligibility": INTAKE_COLUMNS,
    "intake_marked_for_review": INTAKE_COLUMNS,
}


def reviewer_queue(reviewer: str):
    """Per-reviewer queue: marked-for-review pipeline filtered to one reviewer."""
    return {
        "columns": PIPELINE_VIEWS["intake_marked_for_review"],
        "filter": {"status": "review", "assigned_reviewer": reviewer},
    }


def columns_for(pipeline: str):
    return PIPELINE_VIEWS[pipeline]


def is_valid_pipeline(name: str) -> bool:
    return name in PIPELINE_VIEWS
