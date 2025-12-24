from pydantic import BaseModel
from typing import Optional

class AccountBase(BaseModel):
    numero: str
    client_id: int

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: int
    solde: float

    class Config:
        from_attributes = True

class AccountSummary(BaseModel):
    id: int
    numero: str
    solde: float

    class Config:
        from_attributes = True