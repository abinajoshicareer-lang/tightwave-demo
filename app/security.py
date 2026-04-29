from __future__ import annotations

from dataclasses import dataclass

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.models import Role, User


@dataclass(frozen=True)
class AuthContext:
    user: User


def get_api_key(x_api_key: str | None = Header(default=None, alias="X-API-Key")) -> str:
    if not x_api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing X-API-Key")
    return x_api_key


def authenticate(db: Session, api_key: str) -> User:
    user = db.query(User).filter(User.api_key == api_key).one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")
    return user


def require_user(db: Session = Depends(), api_key: str = Depends(get_api_key)) -> AuthContext:
    # Note: db Session is provided by dependency override in main.py
    user = authenticate(db, api_key)
    return AuthContext(user=user)


def require_role(*roles: Role):
    def _dep(ctx: AuthContext = Depends(require_user)) -> AuthContext:
        if ctx.user.role not in roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
        return ctx

    return _dep

