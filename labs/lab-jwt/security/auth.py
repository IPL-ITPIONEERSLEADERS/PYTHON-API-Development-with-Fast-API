from datetime import datetime, timedelta
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from crud.user_crud import get_user_by_email


from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from database import get_db


# 🔑 À externaliser en variable d'environnement en prod
SECRET_KEY = "bankapi_jwt_secret_key_2025"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30



def create_access_token( data : dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            return None
        return email
    except JWTError:
        return None


def verify_token_with_role(token: str):
    """Retourne (email, role) ou (None, None) si invalide."""
    try:
        from jose import jwt
        from .auth import SECRET_KEY, ALGORITHM
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role", "user")  # rôle par défaut
        if email is None:
            return None, None
        return email, role
    except Exception:
        return None, None


def get_current_user(db: Session, token: str):
    email = verify_token(token)
    if email is None:
        return None
    return get_user_by_email(db, email)

def get_current_user_with_role(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    email, role = verify_token_with_role(token)
    if email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = get_user_by_email(db, email=email)
    if user is None:
        raise HTTPException(status_code=404, detail="User supprimé")
    # ⬇️ Ajoutez le rôle à l'objet client (ou créez un UserInToken)
    return user

def require_role(required_role: str):
    def role_checker(current_user = Depends(get_current_user_with_role)):
        if current_user.user_role != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Rôle '{required_role}' requis"
            )
        return current_user
    return role_checker