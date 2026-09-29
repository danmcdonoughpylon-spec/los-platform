"""Scienaptic credit decisioning client."""
import os
import requests

SCIENAPTIC_BASE_URL = os.environ.get("SCIENAPTIC_BASE_URL", "https://api.scienaptic.example")
SCIENAPTIC_API_VERSION = "v2"  # v1 sunset by vendor


def submit_application(payload: dict) -> dict:
    """Send an application to Scienaptic and return the decision response."""
    resp = requests.post(
        f"{SCIENAPTIC_BASE_URL}/{SCIENAPTIC_API_VERSION}/decisions",
        json=payload,
        headers={"Authorization": f"Bearer {os.environ['SCIENAPTIC_TOKEN']}"},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()
