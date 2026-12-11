from __future__ import annotations

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..errors import AppError
from ..models import ActivityLog, User
from ..schemas import PYQAnalysisOut
from ..security import get_current_user
from ..services.pyq_analyzer import analyze_subject_pyqs, compute_important_topics
from .subjects import get_owned_subject

router = APIRouter(prefix="/api/v1", tags=["analytics"])


@router.get("/subjects/{subject_id}/pyq-analysis", response_model=PYQAnalysisOut)
def get_pyq_analysis(
    subject_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PYQAnalysisOut:
    subject = get_owned_subject(db, current_user.id, subject_id)
    analysis = analyze_subject_pyqs(db, subject.id)
    if not analysis:
        raise AppError(
            status.HTTP_409_CONFLICT,
            "no_ready_pyqs",
            "This subject has no processed PYQ papers ready for analysis.",
        )

    db.add(
        ActivityLog(
            user_id=current_user.id,
            activity_type="pyq_viewed",
            subject_id=subject.id,
            label=f"Viewed PYQ analysis for {subject.name}",
        )
    )
    db.commit()
    return PYQAnalysisOut(**analysis)


@router.get("/important-topics")
def get_important_topics(
    subject_id: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    if subject_id is not None:
        get_owned_subject(db, current_user.id, subject_id)

    all_topics = compute_important_topics(db, current_user.id, subject_id=subject_id)
    total = len(all_topics)
    start = (page - 1) * page_size
    return {
        "items": all_topics[start : start + page_size],
        "page": page,
        "page_size": page_size,
        "total": total,
    }
