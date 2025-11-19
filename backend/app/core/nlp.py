def detect_language(text: str) -> str:
    """Very simple heuristic detector stub. Replace with actual multilingual model.

    Returns two-letter ISO code like 'en', 'ar'.
    """
    # Naive detection by presence of Arabic characters
    for ch in text:
        if "\u0600" <= ch <= "\u06FF":
            return "ar"
    return "en"