from __future__ import annotations

import re
from collections import Counter

from sqlalchemy.orm import Session

from ..models import Document, DocumentChunk, Subject

_STOPWORDS = {
    "about", "after", "all", "also", "and", "any", "are", "been", "between",
    "both", "but", "can", "define", "describe", "discuss", "each", "explain",
    "for", "from", "have", "how", "into", "marks", "note", "notes", "paper",
    "part", "question", "questions", "short", "that", "the", "their", "this",
    "what", "when", "where", "which", "with", "write", "year", "years",
}


def _extract_years(text: str) -> list[int]:
    return [int(y) for y in re.findall(r"\b(20[1-2][0-9])\b", text)]


def _extract_marks(text: str) -> list[int]:
    marks: list[int] = []
    for match in re.findall(r"\b(\d{1,2})\s*(?:marks?|pts?)\b", text, flags=re.IGNORECASE):
        val = int(match)
        if 1 <= val <= 25:
            marks.append(val)
    return marks


def _extract_key_terms(text: str) -> list[str]:
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9_-]{2,}", text.lower())
    return [w for w in words if w not in _STOPWORDS and not w.isdigit()]


def analyze_subject_pyqs(db: Session, subject_id: str) -> dict:
    """Analyze ready PYQ documents for a subject."""
    pyq_docs = (
        db.query(Document)
        .filter(
            Document.subject_id == subject_id,
            Document.document_type == "pyq",
            Document.status == "ready",
        )
        .all()
    )
    if not pyq_docs:
        return {}

    doc_ids = [d.id for d in pyq_docs]
    chunks = (
        db.query(DocumentChunk)
        .filter(DocumentChunk.document_id.in_(doc_ids))
        .all()
    )

    years: set[int] = set()
    for doc in pyq_docs:
        years.update(_extract_years(doc.file_name))

    term_counts: Counter[str] = Counter()
    marks_counts: Counter[int] = Counter()

    for chunk in chunks:
        years.update(_extract_years(chunk.content))
        for m in _extract_marks(chunk.content):
            marks_counts[m] += 1
        for term in _extract_key_terms(chunk.content):
            term_counts[term] += 1

    top_terms = term_counts.most_common(6)
    total_term_hits = sum(count for _, count in top_terms) or 1

    repeated_questions = [
        {
            "rank": idx,
            "label": term.replace("_", " ").title(),
            "times_asked": count,
        }
        for idx, (term, count) in enumerate(top_terms, start=1)
    ]

    topic_distribution = [
        {
            "topic": term.replace("_", " ").title(),
            "percentage": round((count / total_term_hits) * 100.0, 1),
        }
        for term, count in top_terms[:5]
    ]

    total_marks_hits = sum(marks_counts.values())
    marks_distribution = [
        {
            "marks": mark,
            "count": count,
            "percentage": round((count / total_marks_hits) * 100.0, 1),
        }
        for mark, count in sorted(marks_counts.items())
    ]

    return {
        "subject_id": subject_id,
        "papers_analyzed": len(pyq_docs),
        "years": sorted(years),
        "repeated_questions": repeated_questions,
        "topic_distribution": topic_distribution,
        "marks_distribution": marks_distribution,
    }


def compute_important_topics(
    db: Session,
    user_id: str,
    subject_id: str | None = None,
) -> list[dict]:
    """Compute ranked important topics from ready documents across subjects."""
    query = db.query(Subject).filter(Subject.user_id == user_id)
    if subject_id is not None:
        query = query.filter(Subject.id == subject_id)
    subjects = query.all()

    topics: list[dict] = []
    for subj in subjects:
        chunks = (
            db.query(DocumentChunk)
            .join(Document, DocumentChunk.document_id == Document.id)
            .filter(Document.subject_id == subj.id, Document.status == "ready")
            .all()
        )
        term_counts: Counter[str] = Counter()
        for chunk in chunks:
            for term in _extract_key_terms(chunk.content):
                term_counts[term] += 1

        for term, count in term_counts.most_common(5):
            if count >= 6:
                priority = "very_high"
            elif count >= 4:
                priority = "high"
            elif count >= 2:
                priority = "medium"
            else:
                priority = "low"
            topics.append(
                {
                    "topic": term.replace("_", " ").title(),
                    "subject_id": subj.id,
                    "subject_name": subj.name,
                    "reason": f"Appears {count} times across your uploaded materials",
                    "priority": priority,
                    "_score": count,
                }
            )

    topics.sort(key=lambda item: item["_score"], reverse=True)
    for idx, item in enumerate(topics, start=1):
        item["rank"] = idx
        item.pop("_score", None)
    return topics
