from __future__ import annotations

import uuid
from pathlib import Path

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    File,
    Form,
    Query,
    Response,
    UploadFile,
    status,
)
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from ..config import settings
from ..database import get_db
from ..errors import AppError
from ..models import ActivityLog, Document, User
from ..schemas import DocumentOut, DocumentUploadOut
from ..security import get_current_user
from ..services.document_processor import ALLOWED_EXTENSIONS, process_document_job
from .subjects import get_owned_subject

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])


def _doc_out(doc: Document) -> DocumentOut:
    return DocumentOut(
        id=doc.id,
        file_name=doc.file_name,
        file_type=doc.file_type,
        subject_id=doc.subject_id,
        document_type=doc.document_type,
        status=doc.status,
        page_count=doc.page_count,
        chunk_count=doc.chunk_count,
        error_message=doc.error_message,
        uploaded_at=doc.uploaded_at,
    )


def _get_owned_document(db: Session, user_id: str, document_id: str) -> Document:
    doc = (
        db.query(Document)
        .filter(Document.id == document_id, Document.user_id == user_id)
        .first()
    )
    if doc is None:
        raise AppError(
            status.HTTP_404_NOT_FOUND,
            "document_not_found",
            "Document not found.",
        )
    return doc


@router.post("", response_model=DocumentUploadOut, status_code=status.HTTP_202_ACCEPTED)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    subject_id: str = Form(...),
    document_type: str = Form(default="notes"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DocumentUploadOut:
    subject = get_owned_subject(db, current_user.id, subject_id)

    if document_type not in {"notes", "pyq"}:
        raise AppError(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            "validation_error",
            "document_type must be 'notes' or 'pyq'.",
        )

    original_name = Path(file.filename or "upload").name
    ext = Path(original_name).suffix.lstrip(".").lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise AppError(
            status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            "unsupported_file_type",
            "Allowed file types are PDF, DOCX, TXT, JPG, and PNG.",
        )

    content = await file.read()
    if len(content) > settings.max_upload_bytes:
        raise AppError(
            status.HTTP_413_CONTENT_TOO_LARGE,
            "file_too_large",
            "This file is larger than the 20 MB limit.",
        )

    doc_id = str(uuid.uuid4())
    user_upload_dir = settings.upload_dir / current_user.id
    user_upload_dir.mkdir(parents=True, exist_ok=True)
    storage_path = user_upload_dir / f"{doc_id}_{original_name}"
    storage_path.write_bytes(content)

    doc = Document(
        id=doc_id,
        user_id=current_user.id,
        subject_id=subject.id,
        file_name=original_name,
        file_type=ext,
        storage_path=str(storage_path),
        document_type=document_type,
        status="queued",
    )
    db.add(doc)
    db.add(
        ActivityLog(
            user_id=current_user.id,
            activity_type="upload",
            subject_id=subject.id,
            label=f"Uploaded {subject.name} {'PYQ' if document_type == 'pyq' else 'notes'}",
        )
    )
    db.commit()
    db.refresh(doc)

    background_tasks.add_task(process_document_job, doc.id)

    return DocumentUploadOut(
        id=doc.id,
        file_name=doc.file_name,
        subject_id=doc.subject_id,
        document_type=doc.document_type,
        status=doc.status,
        uploaded_at=doc.uploaded_at,
    )


@router.get("")
def list_documents(
    subject_id: str | None = Query(default=None),
    document_type: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    query = db.query(Document).filter(Document.user_id == current_user.id)
    if subject_id is not None:
        query = query.filter(Document.subject_id == subject_id)
    if document_type is not None:
        query = query.filter(Document.document_type == document_type)

    total = query.count()
    items = (
        query.order_by(Document.uploaded_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )
    return {
        "items": [_doc_out(d) for d in items],
        "page": page,
        "page_size": page_size,
        "total": total,
    }


@router.get("/{document_id}", response_model=DocumentOut)
def get_document(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DocumentOut:
    doc = _get_owned_document(db, current_user.id, document_id)
    return _doc_out(doc)


@router.get("/{document_id}/file")
def download_document_file(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> FileResponse:
    doc = _get_owned_document(db, current_user.id, document_id)
    file_path = Path(doc.storage_path)
    if not file_path.exists():
        raise AppError(
            status.HTTP_404_NOT_FOUND,
            "file_not_found",
            "Stored file could not be found.",
        )
    return FileResponse(
        path=str(file_path),
        filename=doc.file_name,
        content_disposition_type="attachment",
    )


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    doc = _get_owned_document(db, current_user.id, document_id)
    file_path = Path(doc.storage_path)
    db.delete(doc)
    db.commit()
    if file_path.exists():
        file_path.unlink(missing_ok=True)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
