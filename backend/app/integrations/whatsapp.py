"""WhatsApp integration stubs. In production, use WhatsApp Business API for outbound messages.

Inbound messages are handled via /api/v1/webhook/whatsapp.
"""

def format_reply(text: str) -> dict:
    return {"type": "text", "text": text}