from __future__ import annotations

import httpx
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..errors import AppError
from ..models import User
from ..schemas import (
    AuthGoogleRequest,
    AuthLoginRequest,
    AuthRegisterRequest,
    AuthResponse,
    AuthUserOut,
)
from ..security import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


def _auth_response(user: User) -> AuthResponse:
    token = create_access_token(user.id)
    return AuthResponse(
        access_token=token,
        token_type="bearer",
        user=AuthUserOut(id=user.id, name=user.name, email=user.email),
    )


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register(payload: AuthRegisterRequest, db: Session = Depends(get_db)) -> AuthResponse:
    email = payload.email.strip().lower()
    existing = db.query(User).filter(User.email == email).first()
    if existing is not None:
        raise AppError(
            status.HTTP_409_CONFLICT,
            "email_already_registered",
            "An account with this email already exists.",
        )

    user = User(
        name=payload.name.strip(),
        email=email,
        password_hash=hash_password(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return _auth_response(user)


@router.post("/login", response_model=AuthResponse)
def login(payload: AuthLoginRequest, db: Session = Depends(get_db)) -> AuthResponse:
    email = payload.email.strip().lower()
    user = db.query(User).filter(User.email == email).first()
    if (
        user is None
        or not user.password_hash
        or not verify_password(payload.password, user.password_hash)
    ):
        raise AppError(
            status.HTTP_401_UNAUTHORIZED,
            "invalid_credentials",
            "Invalid email or password.",
        )
    return _auth_response(user)


@router.post("/google", response_model=AuthResponse)
def google_login(payload: AuthGoogleRequest, db: Session = Depends(get_db)) -> AuthResponse:
    try:
        resp = httpx.get(
            "https://oauth2.googleapis.com/tokeninfo",
            params={"id_token": payload.id_token},
            timeout=10.0,
        )
        if resp.status_code != 200:
            raise ValueError("Invalid tokeninfo response")
        info = resp.json()
        email = info.get("email", "").strip().lower()
        name = info.get("name") or email.split("@")[0]
        if not email:
            raise ValueError("No email in Google token")
    except Exception as exc:
        raise AppError(
            status.HTTP_401_UNAUTHORIZED,
            "invalid_google_token",
            "Google ID token could not be verified.",
        ) from exc

    user = db.query(User).filter(User.email == email).first()
    if user is None:
        user = User(name=name, email=email, password_hash=None)
        db.add(user)
        db.commit()
        db.refresh(user)

    return _auth_response(user)
