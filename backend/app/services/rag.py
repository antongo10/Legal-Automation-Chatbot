"""Lightweight RAG pipeline with a local filesystem retriever.

This implementation avoids external dependencies and provides a simple keyword-based
retrieval over .md/.txt documents under settings.LEGAL_DOCS_DIR. It can be replaced or
augmented later with Pinecone/LangChain when desired.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple

from app.core.config import settings


@dataclass
class Document:
    id: str
    title: str
    text: str
    path: str


def _tokenize(text: str) -> List[str]:
    return re.findall(r"\w+", text.lower())


class SimpleInvertedIndex:
    def __init__(self, documents: List[Document]):
        self.documents = documents
        self.index: Dict[str, Dict[str, int]] = {}
        for doc in documents:
            tokens = _tokenize(doc.text)
            counts: Dict[str, int] = {}
            for t in tokens:
                counts[t] = counts.get(t, 0) + 1
            for t, c in counts.items():
                self.index.setdefault(t, {})[doc.id] = c

    def search(self, query: str, k: int = 3) -> List[Tuple[Document, float]]:
        q_tokens = _tokenize(query)
        scores: Dict[str, float] = {}
        for qt in q_tokens:
            postings = self.index.get(qt, {})
            for doc_id, tf in postings.items():
                scores[doc_id] = scores.get(doc_id, 0.0) + float(tf)
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        results: List[Tuple[Document, float]] = []
        for doc_id, score in ranked[:k]:
            doc = next((d for d in self.documents if d.id == doc_id), None)
            if doc:
                results.append((doc, score))
        return results


_INDEX: Optional[SimpleInvertedIndex] = None


def _load_local_documents(dir_path: str) -> List[Document]:
    documents: List[Document] = []
    if not os.path.isdir(dir_path):
        return documents
    for root, _, files in os.walk(dir_path):
        for fname in files:
            if not (fname.endswith(".md") or fname.endswith(".txt")):
                continue
            path = os.path.join(root, fname)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
                title = text.splitlines()[0].strip() if text.splitlines() else fname
                doc_id = os.path.relpath(path, dir_path)
                documents.append(Document(id=doc_id, title=title, text=text, path=path))
            except Exception:
                # Skip unreadable files
                continue
    return documents


def _build_index_if_needed() -> None:
    global _INDEX
    if _INDEX is not None:
        return
    docs = _load_local_documents(settings.LEGAL_DOCS_DIR)
    if docs:
        _INDEX = SimpleInvertedIndex(docs)
    else:
        _INDEX = None


def _extract_snippet(doc: Document, query: str, max_chars: int = 500) -> str:
    lines = doc.text.splitlines()
    q_tokens = set(_tokenize(query))
    # try to find a line with most query tokens
    best_line = None
    best_count = 0
    for line in lines:
        count = sum(1 for t in _tokenize(line) if t in q_tokens)
        if count > best_count:
            best_count = count
            best_line = line
    if best_line and best_line.strip():
        snippet = best_line.strip()
    else:
        snippet = doc.text[:max_chars]
    snippet = snippet.strip()
    if len(snippet) > max_chars:
        snippet = snippet[:max_chars] + "..."
    return f"{doc.title}:\n{snippet}"


def retrieve_legal_guidance(query: str) -> Optional[Dict[str, str]]:
    """Return a small guidance dict using local retrieval, or None if no docs/index.

    Response format: {"guidance": str, "source": str}
    """
    _build_index_if_needed()
    if _INDEX is None:
        return None
    results = _INDEX.search(query, k=3)
    if not results:
        return None
    snippets = [_extract_snippet(doc, query) for doc, _ in results]
    guidance = "\n\n".join(snippets)
    return {"guidance": guidance, "source": "local"}


# Optional: S3/Pinecone adapters (guarded imports). Implement later as needed.
def ingest_from_s3(prefix: str) -> int:
    """Placeholder: return count of ingested docs. Not implemented without boto3."""
    try:
        import boto3  # type: ignore
        # TODO: list S3 objects under prefix, download to LEGAL_DOCS_DIR, rebuild index
        return 0
    except Exception:
        return 0


def use_pinecone_retriever() -> bool:
    """Placeholder: indicates if Pinecone retriever is available."""
    try:
        import pinecone  # type: ignore
        return True
    except Exception:
        return False