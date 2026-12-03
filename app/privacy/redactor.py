import re

def redact_pii(text: str):

    text = re.sub(
        r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
        "[REDACTED_PAN]",
        text
    )

    text = re.sub(
        r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
        "[REDACTED_PHONE]",
        text
    )

    return text
