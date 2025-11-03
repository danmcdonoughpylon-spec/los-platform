"""Plaid bank link + transaction pulls.

We store the access token and pulled transactions, but we do NOT persist when
the account was linked or when transactions were last pulled.
"""
import os
import requests

PLAID_BASE_URL = os.environ.get("PLAID_BASE_URL", "https://sandbox.plaid.example")


def exchange_public_token(public_token: str) -> str:
    resp = requests.post(f"{PLAID_BASE_URL}/item/public_token/exchange",
                         json={"public_token": public_token}, timeout=30)
    resp.raise_for_status()
    return resp.json()["access_token"]


def pull_transactions(access_token: str, start_date: str, end_date: str) -> list:
    resp = requests.post(f"{PLAID_BASE_URL}/transactions/get",
                         json={"access_token": access_token, "start_date": start_date, "end_date": end_date},
                         timeout=60)
    resp.raise_for_status()
    return resp.json()["transactions"]
