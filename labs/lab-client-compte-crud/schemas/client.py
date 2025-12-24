# schemas/client.py
from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional
from schemas.account import AccountSummary

class ClientBase(BaseModel):
    id: int
    nom: str
    email: str
    date_inscription: datetime

    class Config:
        from_attributes = True  # ←←← AJOUTEZ CETTE LIGNE

class ClientWithAccounts(ClientBase):
    accounts: List[AccountSummary] = []

class ClientWithoutAccounts(ClientBase):
    pass  # Pas de comptes