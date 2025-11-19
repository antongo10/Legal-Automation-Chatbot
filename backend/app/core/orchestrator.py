from typing import Dict

from loguru import logger

from app.core.nlp import detect_language
from app.services.rag import retrieve_legal_guidance


def _is_legal_query(text: str) -> bool:
    keywords = [
        "license", "visa", "tax", "vat", "corporate", "freezone",
        "llc", "sole establishment", "trade license", "immigration",
        "labour", "employment", "regulation", "compliance"
    ]
    text_lower = text.lower()
    return any(k in text_lower for k in keywords)


async def process_message(user_id: str, text: str, channel: str, lang_hint: str | None = None) -> Dict:
    """Core orchestrator stub: detects language, routes to legal RAG (future), and builds reply."""
    lang = lang_hint or detect_language(text)
    logger.info(f"Processing message from {user_id} via {channel} (lang={lang}): {text}")

    legal = _is_legal_query(text)
    if legal:
        # Query RAG pipeline for UAE legal corpus (local retriever)
        guidance = retrieve_legal_guidance(text)
        base = (
            "Thanks for your message. I'm a UAE business law assistant. "
            "For licensing, visas, and compliance, I can guide you step-by-step. "
            f"You said: '{text}'."
        )
        if guidance:
            reply = base + "\n\nRelevant guidance (beta):\n" + guidance["guidance"]
        else:
            reply = base + "\n\nNo local guidance found yet. Please refine your query or add docs."
        domain = "legal"
    else:
        reply = (
            "Hello! I assist with UAE company formation, visas, VAT, and compliance. "
            "Ask me about trade licenses, free zones, or immigration steps."
        )
        domain = "general"

    meta = {"lang": lang, "domain": domain}
    return {"reply": reply, "meta": meta}