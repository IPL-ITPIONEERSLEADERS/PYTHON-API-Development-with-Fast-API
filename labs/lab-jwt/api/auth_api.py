from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from crud.user_crud import create_user, authenticate_user, get_user_by_email
from schemas.user import UserCreate, UserLogin
from security.auth import create_access_token

from database import get_db  # ← Import depuis database.py


router = APIRouter(prefix="/auth", tags=["auth"])

# 🔹 Création d’un utilisateur (ex: admin)
@router.post("/users", response_model=dict, status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    create_user(db, user)
    return {"message": "Utilisateur créé"}

# 🔹 Login → retourne un token (comme dans OAuth2 classique)
@router.post("/token")
def login(
    form_data : OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiants invalides",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.email, "role": user.user_role})
    return {"access_token": access_token, "token_type": "bearer"}

# 🔹 (Optionnel) Login avec JSON (pour les apps mobiles/web modernes)
@router.post("/login")
def login_json(
    credentials: UserLogin,
    db: Session = Depends(get_db)
):
    user = authenticate_user(db, credentials.email, credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Identifiants invalides")
    access_token = create_access_token(data={"sub": user.email, "role": user.user_role})
    return {"access_token": access_token, "token_type": "bearer"}