from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from security.auth import get_current_user_with_role, require_role
from schemas import client as client_schemas, account as account_schemas
from crud import client_crud as crud_client, account_crud as crud_account

router = APIRouter(prefix="/secure", tags=["secure"])

# 1. /secure/clients → tout utilisateur authentifié (role user ou admin)
@router.get("/clients", response_model=list[client_schemas.ClientBase])
def get_all_clients_secure(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user_with_role)  # ← juste authentifié
):
    return crud_client.get_clients(db)

# 2. /secure/clients/{id} → seulement le client lui-même (ou admin)
@router.get("/clients/{client_id}", response_model=client_schemas.ClientBase)
def get_client_secure(
    client_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user_with_role)
):
    # Seul le client lui-même ou un admin peut accéder
    if current_user.user_role != "user":
        raise HTTPException(status_code=403, detail="Accès refusé")
    client = crud_client.get_client(db, client_id)
    if not client:
        raise HTTPException(404, "Client non trouvé")
    return client

# 3. /secure/accounts → seulement les admins
@router.get("/accounts", response_model=list[account_schemas.Account])
def get_all_accounts_secure(
    db: Session = Depends(get_db),
    current_user = Depends(require_role("admin"))  # ← rôle strict
):
    return crud_account.get_accounts(db)