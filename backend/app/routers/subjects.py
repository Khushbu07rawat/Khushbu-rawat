from __future__ import annotations

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from ..database import get_db
from ..errors import AppError
from ..models import Document, Subject, User
from ..schemas import SubjectCreateRequest, SubjectOut, SubjectUpdateRequest
from ..security import get_current_user

router = APIRouter(prefix="/api/v1/subjects", tags=["subjects"])


def _subject_out(db: Session, subject: Subject) -> SubjectOut:
    notes_count = (
        db.query(func.count(Document.id))
        .filter(Document.subject_id == subject.id, Document.document_type == "notes")
        .scalar()
        or 0
    )
    pyq_count = (
        db.query(func.count(Document.id))
        .filter(Document.subject_id == subject.id, Document.document_type == "pyq")
        .scalar()
        or 0
    )
    return SubjectOut(
        id=subject.id,
        name=subject.name,
        notes_count=notes_count,
        pyq_count=pyq_count,
        created_at=subject.created_at,
    )


def get_owned_subject(db: Session, user_id: str, subject_id: str) -> Subject:
    subject = (
        db.query(Subject)
        .filter(Subject.id == subject_id, Subject.user_id == user_id)
        .first()
    )
    if subject is None:
        raise AppError(
            status.HTTP_404_NOT_FOUND,
            "subject_not_found",
            "Subject not found.",
        )
    return subject


@router.get("")
def list_subjects(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    base_q = db.query(Subject).filter(Subject.user_id == current_user.id)
    total = base_q.count()
    items = (
        base_q.order_by(Subject.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return {
        "items": [_subject_out(db, s) for s in items],
        "page": page,
        "page_size": page_size,
        "total": total,
    }


@router.post("", response_model=SubjectOut, status_code=status.HTTP_201_CREATED)
def create_subject(
    payload: SubjectCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SubjectOut:
    name = payload.name.strip()
    existing = (
        db.query(Subject)
        .filter(
            Subject.user_id == current_user.id,
            func.lower(Subject.name) == name.lower(),
        )
        .first()
    )
    if existing is not None:
        raise AppError(
            status.HTTP_409_CONFLICT,
            "subject_already_exists",
            "A subject with this name already exists.",
        )

    subject = Subject(user_id=current_user.id, name=name)
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return _subject_out(db, subject)


@router.get("/{subject_id}", response_model=SubjectOut)
def get_subject(
    subject_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SubjectOut:
    subject = get_owned_subject(db, current_user.id, subject_id)
    return _subject_out(db, subject)


@router.patch("/{subject_id}", response_model=SubjectOut)
def update_subject(
    subject_id: str,
    payload: SubjectUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SubjectOut:
    subject = get_owned_subject(db, current_user.id, subject_id)
    new_name = payload.name.strip()
    duplicate = (
        db.query(Subject)
        .filter(
            Subject.user_id == current_user.id,
            Subject.id != subject.id,
            func.lower(Subject.name) == new_name.lower(),
        )
        .first()
    )
    if duplicate is not None:
        raise AppError(
            status.HTTP_409_CONFLICT,
            "subject_already_exists",
            "A subject with this name already exists.",
        )

    subject.name = new_name
    db.commit()
    db.refresh(subject)
    return _subject_out(db, subject)


@router.delete("/{subject_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subject(
    subject_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    subject = get_owned_subject(db, current_user.id, subject_id)
    db.delete(subject)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
