import re


def anonymize_text(text: str) -> str:
    """Simple anonymization: mask emails and phone numbers. Extend for IDs, addresses, etc."""
    # Mask emails
    text = re.sub(r"([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+)\.(\w+)", "<email:redacted>", text)
    # Mask phone numbers (very naive)
    text = re.sub(r"\+?\d[\d\s\-]{6,}\d", "<phone:redacted>", text)
    return text