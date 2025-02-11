"""Borrowers and co-borrowers on an application."""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Address:
    line1: str
    city: str
    state: str
    postal_code: str

    def normalized(self) -> str:
        return f"{self.line1.strip().lower()}|{self.city.strip().lower()}|{self.state.upper()}|{self.postal_code[:5]}"


@dataclass
class Contact:
    contact_id: str
    application_id: str
    role: str                      # "borrower" | "co_borrower" | "guarantor"
    name: str
    ownership_pct: float           # 0-100
    address: Optional[Address] = None
