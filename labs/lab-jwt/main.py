from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models.client import Client
from models.account import Account
from crud.client_crud import create_client, get_clients, get_client, get_client_by_email, get_clients_with_accounts
from crud.account_crud import create_account, create_account_fields, get_accounts, get_accounts_by_client

from schemas import account as schema_account
from schemas.client import ClientWithAccounts, ClientWithoutAccounts
from typing import List

from api import auth_api  # ← ajout de auth_api
from api import secure_api  # ← votre nouveau fichier
from database import get_db  # ← Import depuis database.py


# Crée les tables
Base.metadata.create_all(bind=engine)
# Client.metadata.create_all(bind=engine)

# app = FastAPI(title="BankAPI - Étape Client et Compte")


app = FastAPI(
    title="🏦 BankAPI",
    description="""
    API bancaire sécurisée pour la gestion des **clients** et **comptes**.

    ## Fonctionnalités
    - Création et consultation de clients
    - Ouverture de comptes
    - Opérations bancaires de base

    _Conçue pour la formation Python + IA._
    """,
    version="1.2.0",
    terms_of_service="http://example.com/terms/",
    contact={
        "name": "Équipe Pédagogique",
        "url": "https://votre-formation.com",
        "email": "contact@formation-python.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    servers=[
        {"url": "http://localhost:8000", "description": "Environnement local"},
        {"url": "https://api.bankapi.demo", "description": "Démo en ligne"},
    ],
)


app.include_router(auth_api.router)  # ← ici
app.include_router(secure_api.router)


#@app.post("/clients/")
@app.post(
    "/clients/",
    #response_model=ClientCreate,
    status_code=status.HTTP_201_CREATED,
    summary="🆕 Créer un nouveau client",
    description="""
    Crée un client bancaire avec les informations fournies.
    
    - **nom** : doit être non vide
    - **email** : doit être unique
    
    Retourne le client créé avec son ID.
    """,
    tags=["Clients"],
    responses={
        400: {
            "description": "Email déjà utilisé",
            "content": {
                "application/json": {
                    "example": {"detail": "Email déjà utilisé"}
                }
            }
        }
    }
)
def create_client_api(nom: str, email: str, db: Session = Depends(get_db)):
    db_client = get_client_by_email(db, email=email)
    if db_client:
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    return create_client(db=db, nom=nom, email=email)

@app.get("/clients/")
def read_clients(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return get_clients(db, skip=skip, limit=limit)

@app.get("/clients/{client_id}")
def read_client(client_id: int, db: Session = Depends(get_db)):
    db_client = get_client(db, client_id=client_id)
    if db_client is None:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return db_client

@app.get("/v2/clients/")
def read_clients(
    withAccounts: bool = Query(False, description="Inclure les comptes bancaires"),
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    if withAccounts:
        clients = get_clients_with_accounts(db, skip=skip, limit=limit)
        return [ClientWithAccounts.model_validate(c) for c in clients]
    else:
        clients = get_clients(db, skip=skip, limit=limit)
        return [ClientWithoutAccounts.model_validate(c) for c in clients]

# === ENDPOINTS COMPTES ===

@app.post("/accounts/", response_model=schema_account.Account, status_code=status.HTTP_201_CREATED)
def post_account(
    account: schema_account.AccountCreate,
    db: Session = Depends(get_db)
):
    # Vérifie que le client existe
    client = get_client(db, account.client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return create_account_fields(db=db, numero=account.numero, client_id=account.client_id)
    # return create_account(db=db, account=account)

@app.get("/accounts/", response_model=List[schema_account.Account])
def get_all_accounts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return get_accounts(db, skip=skip, limit=limit)

@app.get("/clients/{client_id}/accounts") #, response_model=List[schema_account.Account])
def read_accounts_by_client(
    client_id: int,
    db: Session = Depends(get_db)
):
    # Vérifie que le client existe
    client = get_client(db=db, client_id=client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client non trouvé")
    return get_accounts_by_client(db=db, client_id=client_id)