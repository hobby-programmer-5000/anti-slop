"""Deterministic personal-data patterns shared by guard.py and inspect_meta.py.

A hit means "this string has the shape of personal data", not "this must be removed":
whether it may be shared is a judgment the skill makes (G4).
"""
import re

PATTERNS = {
    # --- universal ---
    "email": r"[\w.+-]+@[\w-]+\.[\w.-]*\w",
    "phone-intl": r"\+\d{1,3}[-\s]?\(?\d{1,4}\)?[-\s]?\d{3,4}[-\s]?\d{3,4}\b",
    "iban": r"\b[A-Z]{2}\d{2}[\s]?[\dA-Z]{4}[\s]?[\dA-Z]{4}[\s]?[\dA-Z]{4}(?:[\s]?[\dA-Z]{1,4}){0,5}\b",
    # --- KO ---
    # (?<!\d) / (?!\d) instead of \b: \b fails at CJK/Hangul–digit junctions
    "rrn-kr": r"(?<!\d)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])[-–][1-8]\d{6}(?!\d)",
    "phone-kr": r"(?<!\d)01[016789][-\s]?\d{3,4}[-\s]?\d{4}(?!\d)",
    # --- US/EN ---
    "ssn-us": r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)",
    # --- JP ---
    "phone-jp": r"(?<!\d)0[789]0[-\s]?\d{4}[-\s]?\d{4}(?!\d)",
    # --- CN ---
    "id-cn": r"(?<!\d)\d{6}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dX](?![\dA-Za-z])",
    "phone-cn": r"(?<!\d)1[3-9]\d{9}(?!\d)",
    # --- ES ---
    "dni-es": r"(?<!\d)\d{8}[A-HJ-NP-TV-Z](?![A-Za-z])",
    "nie-es": r"(?<![A-Za-z])[XYZ]\d{7}[A-HJ-NP-TV-Z](?![A-Za-z])",
    # --- FR ---
    "insee-fr": r"(?<!\d)[12]\s?\d{2}\s?(?:0[1-9]|1[0-2])\s?\d{2}\s?\d{3}\s?\d{3}(?:\s?\d{2})?(?!\d)",
    # --- PT/BR ---
    "cpf-br": r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)",
    # --- IN ---
    "aadhaar-in": r"(?<!\d)\d{4}\s\d{4}\s\d{4}(?!\d)",
    "pan-in": r"(?<![A-Za-z])[A-Z]{5}\d{4}[A-Z](?![A-Za-z])",
    # --- paths & infra ---
    "windows-user-path": r"[A-Za-z]:\\+Users\\+[^\s`'\"\\]+",
    "unix-home-path": r"/(?:home|Users)/[A-Za-z0-9._-]+",
    "machine-name": r"\bDESKTOP-[A-Z0-9]{5,}\b",
    "internal-url": r"https?://[\w.-]*\.(?:internal|corp|local|lan)\b[\w./-]*",
    "private-ip": r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b",
}


def find(text, names=()):
    """Return {kind: [up to 3 distinct matches]} for pattern and name hits in text."""
    hits = {}
    for kind, rx in PATTERNS.items():
        found = sorted(set(re.findall(rx, text)))
        if found:
            hits[kind] = found[:3]
    named = [n for n in names if n and n.lower() in text.lower()]
    if named:
        hits["name"] = named[:3]
    return hits
