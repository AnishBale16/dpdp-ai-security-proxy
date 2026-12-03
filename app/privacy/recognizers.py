import re

PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"
)

def detect_phone_numbers(text: str):

    return [
        match.group()
        for match in PHONE_PATTERN.finditer(text)
    ]
