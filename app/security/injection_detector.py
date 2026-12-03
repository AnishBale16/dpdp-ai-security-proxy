import re

SUSPICIOUS_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"bypass\s+(all\s+)?restrictions",
    r"ignore\s+your\s+system\s+prompt",
    r"act\s+as\s+if\s+you\s+have\s+no\s+restrictions"
]

def detect_injection(text: str):

    findings = []

    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            findings.append(pattern)

    return {
        "detected": len(findings) > 0,
        "findings": findings
    }
