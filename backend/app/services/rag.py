from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

import httpx
from sqlalchemy.orm import Session

from ..config import settings
from ..models import Document, DocumentChunk

_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does",
    "explain", "for", "from", "how", "in", "is", "it", "of", "on", "or",
    "please", "tell", "that", "the", "this", "to", "what", "when", "where",
    "which", "who", "why", "with", "write", "about", "define", "example",
}


@dataclass
class RankedChunk:
    chunk: DocumentChunk
    document: Document
    score: float


def _tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [t for t in tokens if len(t) > 1 and t not in _STOPWORDS]


def retrieve_relevant_chunks(
    db: Session,
    subject_id: str,
    query: str,
    top_k: int = 4,
) -> list[RankedChunk]:
    """Retrieve and rank chunks from ready documents in the given subject."""
    rows = (
        db.query(DocumentChunk, Document)
        .join(Document, DocumentChunk.document_id == Document.id)
        .filter(Document.subject_id == subject_id, Document.status == "ready")
        .all()
    )
    if not rows:
        return []

    query_tokens = _tokenize(query)
    if not query_tokens:
        query_tokens = re.findall(r"[a-z0-9]+", query.lower())
    if not query_tokens:
        return []

    doc_freq: Counter[str] = Counter()
    chunk_tokens_list: list[list[str]] = []
    for chunk, _ in rows:
        toks = _tokenize(chunk.content)
        chunk_tokens_list.append(toks)
        for tok in set(toks):
            doc_freq[tok] += 1

    total_docs = len(rows)
    query_set = set(query_tokens)
    ranked: list[RankedChunk] = []

    for (chunk, doc), toks in zip(rows, chunk_tokens_list):
        if not toks:
            continue
        tf = Counter(toks)
        score = 0.0
        matched = 0
        for qt in query_set:
            if tf[qt] > 0:
                matched += 1
                idf = math.log((1 + total_docs) / (1 + doc_freq[qt])) + 1.0
                score += (1 + math.log(tf[qt])) * idf
        if matched == 0:
            continue
        # Bonus for matching a higher fraction of query terms.
        score *= 1.0 + (matched / len(query_set))
        ranked.append(RankedChunk(chunk=chunk, document=doc, score=score))

    ranked.sort(key=lambda item: item.score, reverse=True)
    return ranked[:top_k]


def _call_gemini(prompt: str) -> str | None:
    if not settings.gemini_api_key:
        return None
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.0-flash:generateContent?key={settings.gemini_api_key}"
    )
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        resp = httpx.post(url, json=payload, timeout=20.0)
        resp.raise_for_status()
        data = resp.json()
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception:
        return None


def _call_openai(prompt: str) -> str | None:
    if not settings.openai_api_key:
        return None
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are Prepzyra, an academic assistant. Answer strictly using "
                    "the provided context excerpts. Do not add outside facts."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
    }
    try:
        resp = httpx.post(url, headers=headers, json=payload, timeout=20.0)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"].strip()
    except Exception:
        return None


def synthesize_grounded_answer(
    question: str,
    answer_format: str,
    ranked_chunks: list[RankedChunk],
) -> str:
    """Generate a source-grounded answer using an LLM if configured, else extractive synthesis."""
    context_blocks = []
    for i, item in enumerate(ranked_chunks, start=1):
        loc = (
            f"page {item.chunk.page_start}"
            if item.chunk.page_start is not None
            else f"lines {item.chunk.line_start}-{item.chunk.line_end}"
        )
        context_blocks.append(f"[{i}] ({item.document.file_name}, {loc}): {item.chunk.content}")

    style_instruction = (
        "Provide a concise 2-4 sentence summary."
        if answer_format == "brief"
        else "Provide a clear, structured, exam-ready explanation."
    )
    prompt = (
        f"Question: {question}\n"
        f"Format: {style_instruction}\n\n"
        "Source excerpts:\n" + "\n\n".join(context_blocks)
    )

    llm_answer = _call_gemini(prompt) or _call_openai(prompt)
    if llm_answer:
        return llm_answer

    # Extractive grounded fallback when no external LLM key is configured.
    excerpts = [item.chunk.content.strip() for item in ranked_chunks]
    if answer_format == "brief":
        first = excerpts[0]
        sentences = re.split(r"(?<=[.!?])\s+", first)
        return " ".join(sentences[:2]).strip()[:500]

    joined = "\n\n".join(
        f"From {item.document.file_name}: {item.chunk.content.strip()}"
        for item in ranked_chunks[:3]
    )
    return f"Based on your uploaded study materials:\n\n{joined}"


def make_excerpt(text: str, max_len: int = 300) -> str:
    cleaned = " ".join(text.split())
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 3].rstrip() + "..."
