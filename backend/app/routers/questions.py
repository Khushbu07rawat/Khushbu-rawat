from __future__ import annotations

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..errors import AppError
from ..models import ActivityLog, Citation, Document, Question, User
from ..schemas import CitationOut, QuestionCreateRequest, QuestionOut
from ..security import get_current_user
from ..services.rag import (
    make_excerpt,
    retrieve_relevant_chunks,
    synthesize_grounded_answer,
)
from .subjects import get_owned_subject

router = APIRouter(prefix="/api/v1/questions", tags=["questions"])


def _question_out(q: Question) -> QuestionOut:
    return QuestionOut(
        id=q.id,
        subject_id=q.subject_id,
        question=q.question,
        answer_format=q.answer_format,
        status=q.status,
        answer=q.answer,
        citations=[
            CitationOut(
                document_id=c.document_id,
                document_name=c.document_name,
                document_type=c.document_type,
                page_start=c.page_start,
                page_end=c.page_end,
                line_start=c.line_start,
                line_end=c.line_end,
                excerpt=c.excerpt,
            )
            for c in q.citations
        ],
        created_at=q.created_at,
    )


@router.post("", response_model=QuestionOut)
def ask_question(
    payload: QuestionCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> QuestionOut:
    subject = get_owned_subject(db, current_user.id, payload.subject_id)

    ready_count = (
        db.query(Document)
        .filter(Document.subject_id == subject.id, Document.status == "ready")
        .count()
    )
    if ready_count == 0:
        raise AppError(
            status.HTTP_409_CONFLICT,
            "no_ready_materials",
            "This subject has no processed materials ready for Q&A yet.",
        )

    cleaned_question = payload.question.strip()
    if not cleaned_question:
        raise AppError(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "validation_error",
            "Question must not be empty.",
        )

    ranked = retrieve_relevant_chunks(db, subject.id, cleaned_question)
    if not ranked:
        question = Question(
            user_id=current_user.id,
            subject_id=subject.id,
            question=cleaned_question,
            answer_format=payload.answer_format,
            status="not_found",
            answer=None,
        )
        db.add(question)
    else:
        answer_text = synthesize_grounded_answer(
            cleaned_question, payload.answer_format, ranked
        )
        question = Question(
            user_id=current_user.id,
            subject_id=subject.id,
            question=cleaned_question,
            answer_format=payload.answer_format,
            status="answered",
            answer=answer_text,
        )
        db.add(question)
        db.flush()

        for item in ranked:
            db.add(
                Citation(
                    question_id=question.id,
                    document_id=item.document.id,
                    document_name=item.document.file_name,
                    document_type=item.document.document_type,
                    page_start=item.chunk.page_start,
                    page_end=item.chunk.page_end,
                    line_start=item.chunk.line_start,
                    line_end=item.chunk.line_end,
                    excerpt=make_excerpt(item.chunk.content),
                )
            )

    db.add(
        ActivityLog(
            user_id=current_user.id,
            activity_type="question",
            subject_id=subject.id,
            label=f"Asked: {cleaned_question[:80]}",
        )
    )
    db.commit()
    db.refresh(question)
    return _question_out(question)


@router.get("")
def list_questions(
    subject_id: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    query = db.query(Question).filter(Question.user_id == current_user.id)
    if subject_id is not None:
        query = query.filter(Question.subject_id == subject_id)

    total = query.count()
    items = (
        query.order_by(Question.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return {
        "items": [_question_out(q) for q in items],
        "page": page,
        "page_size": page_size,
        "total": total,
    }
