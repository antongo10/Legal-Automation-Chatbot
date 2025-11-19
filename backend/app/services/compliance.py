from app.utils.anonymize import anonymize_text


def anonymize_message(text: str) -> str:
    return anonymize_text(text)