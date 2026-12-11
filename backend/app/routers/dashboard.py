from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import ActivityLog, Document, Subject, User
from ..schemas import DashboardCounts, DashboardSummaryOut, RecentActivityOut
from ..security import get_current_user
from ..services.pyq_analyzer import compute_important_topics

router = APIRouter(prefix="/api/v1/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=DashboardSummaryOut)
def get_dashboard_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DashboardSummaryOut:
    subjects_count = db.query(Subject).filter(Subject.user_id == current_user.id).count()
    notes_ready = (
        db.query(Document)
        .filter(
            Document.user_id == current_user.id,
            Document.document_type == "notes",
            Document.status == "ready",
        )
        .count()
    )
    pyqs_ready = (
        db.query(Document)
        .filter(
            Document.user_id == current_user.id,
            Document.document_type == "pyq",
            Document.status == "ready",
        )
        .count()
    )

    topics = compute_important_topics(db, current_user.id)
    high_priority_count = sum(
        1 for t in topics if t["priority"] in {"very_high", "high"}
    )

    activities = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == current_user.id)
        .order_by(ActivityLog.created_at.desc())
        .limit(10)
        .all()
    )

    return DashboardSummaryOut(
        counts=DashboardCounts(
            subjects=subjects_count,
            study_materials=notes_ready,
            pyqs_analyzed=pyqs_ready,
            important_topics=high_priority_count,
        ),
        recent_activity=[
            RecentActivityOut(
                type=a.activity_type,
                subject_id=a.subject_id,
                label=a.label,
                created_at=a.created_at,
            )
            for a in activities
        ],
    )
