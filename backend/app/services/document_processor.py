from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from docx import Document as DocxDocument
from pypdf import PdfReader
from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import Document, DocumentChunk

ALLOWED_EXTENSIONS = {"pdf", "docx", "txt", "jpg", "png"}
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100


@dataclass
class ExtractedChunk:
    chunk_index: int
    content: str
    page_start: int | None
    page_end: int | None
    line_start: int | None
    line_end: int | None


def _chunk_text_block(
    text: str,
    *,
    page_num: int | None = None,
    line_offset: int | None = None,
    start_index: int = 0,
) -> list[ExtractedChunk]:
    cleaned = " ".join(text.split()) if page_num is not None else text.strip()
    if not cleaned:
        return []

    if line_offset is not None:
        lines = text.splitlines()
        chunks: list[ExtractedChunk] = []
        buf: list[str] = []
        buf_len = 0
        chunk_start_line = line_offset
        idx = start_index

        for offset, line in enumerate(lines):
            cur_line_no = line_offset + offset
            if buf_len + len(line) + 1 > CHUNK_SIZE and buf:
                chunks.append(
                    ExtractedChunk(
                        chunk_index=idx,
                        content="\n".join(buf).strip(),
                        page_start=None,
                        page_end=None,
                        line_start=chunk_start_line,
                        line_end=cur_line_no - 1,
                    )
                )
                idx += 1
                buf = []
                buf_len = 0
                chunk_start_line = cur_line_no
            buf.append(line)
            buf_len += len(line) + 1

        if buf and "\n".join(buf).strip():
            chunks.append(
                ExtractedChunk(
                    chunk_index=idx,
                    content="\n".join(buf).strip(),
                    page_start=None,
                    page_end=None,
                    line_start=chunk_start_line,
                    line_end=line_offset + len(lines) - 1,
                )
            )
        return chunks

    chunks = []
    pos = 0
    idx = start_index
    step = max(CHUNK_SIZE - CHUNK_OVERLAP, 1)
    while pos < len(cleaned):
        piece = cleaned[pos : pos + CHUNK_SIZE].strip()
        if piece:
            chunks.append(
                ExtractedChunk(
                    chunk_index=idx,
                    content=piece,
                    page_start=page_num,
                    page_end=page_num,
                    line_start=None,
                    line_end=None,
                )
            )
            idx += 1
        if pos + CHUNK_SIZE >= len(cleaned):
            break
        pos += step
    return chunks


def extract_document_chunks(file_path: Path, file_type: str) -> tuple[int, list[ExtractedChunk]]:
    """Extract text with page or line metadata and split into chunks."""
    ext = file_type.lower()
    chunks: list[ExtractedChunk] = []

    if ext == "pdf":
        reader = PdfReader(str(file_path))
        page_count = len(reader.pages)
        for page_idx, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            chunks.extend(
                _chunk_text_block(text, page_num=page_idx, start_index=len(chunks))
            )
        return page_count, chunks

    if ext == "docx":
        doc = DocxDocument(str(file_path))
        paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        # Approximate ~25 paragraphs per page when Word pagination is unavailable.
        page_size = 25
        page_count = max(1, (len(paragraphs) + page_size - 1) // page_size)
        for page_idx in range(page_count):
            slice_text = "\n".join(
                paragraphs[page_idx * page_size : (page_idx + 1) * page_size]
            )
            chunks.extend(
                _chunk_text_block(slice_text, page_num=page_idx + 1, start_index=len(chunks))
            )
        return page_count, chunks

    if ext == "txt":
        text = file_path.read_text(encoding="utf-8", errors="replace")
        chunks = _chunk_text_block(text, line_offset=1, start_index=0)
        return 1, chunks

    if ext in {"jpg", "png"}:
        # Store a searchable placeholder chunk when OCR is not installed locally.
        placeholder = (
            f"Scanned image document ({file_path.name}). "
            "Enable OCR (Tesseract/PaddleOCR) to index full image text."
        )
        return 1, [
            ExtractedChunk(
                chunk_index=0,
                content=placeholder,
                page_start=1,
                page_end=1,
                line_start=None,
                line_end=None,
            )
        ]

    raise ValueError(f"Unsupported file type: {file_type}")


def process_document_job(document_id: str) -> None:
    """Background task that extracts text, chunks a document, and marks it ready."""
    db: Session = SessionLocal()
    try:
        doc = db.get(Document, document_id)
        if doc is None:
            return

        doc.status = "processing"
        doc.error_message = None
        db.commit()

        page_count, extracted = extract_document_chunks(
            Path(doc.storage_path), doc.file_type
        )

        db.query(DocumentChunk).filter(DocumentChunk.document_id == doc.id).delete()
        for item in extracted:
            db.add(
                DocumentChunk(
                    document_id=doc.id,
                    subject_id=doc.subject_id,
                    chunk_index=item.chunk_index,
                    content=item.content,
                    page_start=item.page_start,
                    page_end=item.page_end,
                    line_start=item.line_start,
                    line_end=item.line_end,
                )
            )

        doc.page_count = page_count
        doc.chunk_count = len(extracted)
        doc.status = "ready"
        db.commit()
    except Exception as exc:
        db.rollback()
        doc = db.get(Document, document_id)
        if doc is not None:
            doc.status = "failed"
            doc.error_message = str(exc)
            db.commit()
    finally:
        db.close()
