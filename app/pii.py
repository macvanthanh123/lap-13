from __future__ import annotations

import hashlib
import re

PII_PATTERNS: dict[str, str] = {
    "email": r"[\w\.-]+@[\w\.-]+\.\w+",

    "phone_vn": r"(?:\+84|0)[ \.-]?\d{3}[ \.-]?\d{3}[ \.-]?\d{3,4}",

    "cccd": r"\b\d{12}\b",

    "credit_card": r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b",

    # Passport Việt Nam (C1234567, B12345678...)
    "passport": r"\b[A-Z][0-9]{7,8}\b",

    # Tax code cá nhân/doanh nghiệp
    "tax_code": r"\b\d{10}(?:-\d{3})?\b",

    # Biển số xe VN
    "license_plate": r"\b\d{2}[A-Z]-\d{3}\.\d{2}\b",

    # Địa chỉ cơ bản
    "address": (
        r"\b(?:số|so|ngõ|ngo|ngách|ngach|hẻm|hem|đường|duong|phố|pho)"
        r"\s+[^\n,;]{3,100}"
    ),
}


def scrub_text(text: str) -> str:
    safe = text
    for name, pattern in PII_PATTERNS.items():
        safe = re.sub(pattern, f"[REDACTED_{name.upper()}]", safe)
    return safe


def summarize_text(text: str, max_len: int = 80) -> str:
    safe = scrub_text(text).strip().replace("\n", " ")
    return safe[:max_len] + ("..." if len(safe) > max_len else "")


def hash_user_id(user_id: str) -> str:
    return hashlib.sha256(user_id.encode("utf-8")).hexdigest()[:12]
