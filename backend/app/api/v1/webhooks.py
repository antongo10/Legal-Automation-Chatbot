from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.orchestrator import process_message

router = APIRouter(tags=["webhooks"])


class WhatsAppPayload(BaseModel):
    user_id: str | None = None
    from_: str | None = None
    text: str | None = None


class TelegramPayload(BaseModel):
    user_id: str | None = None
    chat_id: str | None = None
    text: str | None = None


@router.post("/webhook/whatsapp")
async def whatsapp_webhook(payload: WhatsAppPayload):
    user_id = payload.user_id or payload.from_
    if not user_id:
        raise HTTPException(status_code=400, detail="Missing user identifier")
    text = payload.text or ""
    result = await process_message(user_id=user_id, text=text, channel="whatsapp")
    return {"reply": result["reply"], "meta": result["meta"]}


@router.post("/webhook/telegram")
async def telegram_webhook(payload: TelegramPayload):
    user_id = payload.user_id or payload.chat_id
    if not user_id:
        raise HTTPException(status_code=400, detail="Missing user identifier")
    text = payload.text or ""
    result = await process_message(user_id=user_id, text=text, channel="telegram")
    return {"reply": result["reply"], "meta": result["meta"]}