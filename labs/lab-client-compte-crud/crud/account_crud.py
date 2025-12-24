from sqlalchemy.orm import Session, joinedload
from models.account import Account
from schemas import account as schema_account
from crud.client_crud import get_client

def get_account(db: Session, account_id: int):
    return db.query(Account).filter(Account.id == account_id).first()

def get_accounts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Account).offset(skip).limit(limit).all()

def create_account(db: Session, account : schema_account.AccountCreate):
    db_account = Account(numero=account.numero, client_id=account.client_id)
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account

def create_account_fields (db: Session, numero: str, client_id: int):
    db_account = Account(numero=numero, client_id=client_id)
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account
    
def debit_account(db: Session, account_id: int, amount: float):
    account = db.query(Account).filter(Account.id == account_id).with_for_update().first()
    if account.solde < amount:
        raise HTTPException(status_code=400, detail="Solde insuffisant")
    account.solde -= amount
    db.commit()
    db.refresh(account)
    return account

def get_accounts_by_client(db: Session, client_id: int):
    # Optionnel : vérifier que le client existe
    if not get_client(db=db, client_id=client_id):
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return db.query(Account).filter(Account.client_id == client_id).all()