from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import ProfileOut, ProfileUpdateRequest
from ..security import get_current_user

router = APIRouter(prefix="/api/v1/me", tags=["profile"])


def _to_profile(user: User) -> ProfileOut:
    return ProfileOut(
        id=user.id,
        name=user.name,
        email=user.email,
        college=user.college,
        branch=user.branch,
        semester=user.semester,
        created_at=user.created_at,
    )


@router.get("", response_model=ProfileOut)
def get_me(current_user: User = Depends(get_current_user)) -> ProfileOut:
    return _to_profile(current_user)


@router.patch("", response_model=ProfileOut)
def update_me(
    payload: ProfileUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ProfileOut:
    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        if isinstance(value, str):
            value = value.strip()
        setattr(current_user, field, value)

    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return _to_profile(current_user)
