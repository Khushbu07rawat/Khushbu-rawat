from __future__ import annotations

from datetime import date, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..errors import AppError
from ..models import StudyPlanItem, Subject, User
from ..schemas import (
    StudyPlanItemOut,
    StudyPlanItemUpdateRequest,
    StudyPlanOut,
)
from ..security import get_current_user

router = APIRouter(prefix="/api/v1/study-plan", tags=["study-plan"])


def _item_out(item: StudyPlanItem) -> StudyPlanItemOut:
    return StudyPlanItemOut(
        id=item.id,
        date=item.date,
        subject_id=item.subject_id,
        subject_name=item.subject_name,
        title=item.title,
        duration_minutes=item.duration_minutes,
        details=item.details,
        completed=item.completed,
    )


def _seed_study_plan_if_empty(
    db: Session,
    user: User,
    period: str,
) -> list[StudyPlanItem]:
    subjects = db.query(Subject).filter(Subject.user_id == user.id).all()
    offset_days = 0 if period == "this_week" else (7 if period == "next_week" else 14)
    base_day = date.today() + timedelta(days=offset_days)

    if subjects:
        items = [
            StudyPlanItem(
                user_id=user.id,
                subject_id=subj.id,
                subject_name=subj.name,
                period=period,
                date=(base_day + timedelta(days=idx)).isoformat(),
                title=f"Revise {subj.name} core concepts",
                duration_minutes=90,
                details="Review notes and solve past paper questions",
                completed=False,
            )
            for idx, subj in enumerate(subjects[:4])
        ]
    else:
        items = [
            StudyPlanItem(
                user_id=user.id,
                subject_id=None,
                subject_name="General Preparation",
                period=period,
                date=base_day.isoformat(),
                title="Add subjects and upload study materials",
                duration_minutes=60,
                details="Organize syllabus notes and previous year papers",
                completed=False,
            )
        ]

    db.add_all(items)
    db.commit()
    for item in items:
        db.refresh(item)
    return items


@router.get("", response_model=StudyPlanOut)
def get_study_plan(
    period: Literal["this_week", "next_week", "this_month"] = Query(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> StudyPlanOut:
    items = (
        db.query(StudyPlanItem)
        .filter(
            StudyPlanItem.user_id == current_user.id,
            StudyPlanItem.period == period,
        )
        .order_by(StudyPlanItem.date.asc())
        .all()
    )
    if not items:
        items = _seed_study_plan_if_empty(db, current_user, period)

    return StudyPlanOut(
        period=period,
        items=[_item_out(item) for item in items],
    )


@router.patch("/items/{item_id}", response_model=StudyPlanItemOut)
def update_study_plan_item(
    item_id: str,
    payload: StudyPlanItemUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> StudyPlanItemOut:
    item = (
        db.query(StudyPlanItem)
        .filter(
            StudyPlanItem.id == item_id,
            StudyPlanItem.user_id == current_user.id,
        )
        .first()
    )
    if item is None:
        raise AppError(
            status.HTTP_404_NOT_FOUND,
            "study_plan_item_not_found",
            "Study plan item not found.",
        )

    item.completed = payload.completed
    db.commit()
    db.refresh(item)
    return _item_out(item)
