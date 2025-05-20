import json
from datetime import datetime
from pathlib import Path

from los.models.application import Application
from los.integrations.scienaptic.mapper import apply_decision

FIXTURES = Path(__file__).parent / "fixtures"


def test_maps_application_id_from_v1_response():
    response = json.loads((FIXTURES / "scienaptic_v1_response.json").read_text())
    app = Application(application_id=None, created_date=datetime(2025, 5, 1), status="new", stage="intake")
    apply_decision(app, response)
    assert app.application_id == "APP-2025-004417"
    assert app.scienaptic_grade == "B+"
