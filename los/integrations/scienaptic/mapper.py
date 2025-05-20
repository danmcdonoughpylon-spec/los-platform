"""Maps a Scienaptic decision response onto our Application."""
from los.models.application import Application


def apply_decision(app: Application, response: dict) -> Application:
    app.application_id = response.get("appId")
    app.scienaptic_score = response.get("score")
    app.scienaptic_grade = response.get("grade")
    return app
