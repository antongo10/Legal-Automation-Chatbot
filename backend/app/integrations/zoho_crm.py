from typing import Optional

import httpx

from app.core.config import settings


async def push_conversation_summary(user_id: str, summary: str) -> Optional[dict]:
    """Stub for pushing conversation summary to Zoho CRM."""
    if not (settings.ZOHO_CLIENT_ID and settings.ZOHO_CLIENT_SECRET and settings.ZOHO_REFRESH_TOKEN):
        return None

    # TODO: Implement OAuth token exchange and actual CRM sync
    async with httpx.AsyncClient(timeout=10) as client:
        # This is a placeholder endpoint
        url = f"{settings.ZOHO_BASE_URL}/Leads"
        payload = {"Description": summary, "External_User_Id": user_id}
        try:
            resp = await client.post(url, json=payload)
            return {"status_code": resp.status_code}
        except Exception:
            return None