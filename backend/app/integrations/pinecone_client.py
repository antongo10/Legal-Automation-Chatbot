from typing import Optional

from app.core.config import settings


def get_pinecone_client() -> Optional[object]:
    """Return a Pinecone client placeholder."""
    if not settings.PINECONE_API_KEY:
        return None
    try:
        from pinecone import Pinecone
        return Pinecone(api_key=settings.PINECONE_API_KEY)
    except Exception:
        return None