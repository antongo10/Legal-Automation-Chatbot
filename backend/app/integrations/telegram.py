"""Telegram integration stubs. In production, use Bot API for outbound messages.

Inbound messages are handled via /api/v1/webhook/telegram.
"""

def format_reply(text: str) -> dict:
    return {"text": text}