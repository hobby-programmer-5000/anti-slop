"""Deterministic personal-data patterns shared by guard.py and inspect_meta.py.

A hit means "this string has the shape of personal data", not "this must be removed":
whether it may be shared is a judgment the skill makes (G4).
"""
import re

PATTERNS = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.-]*\w",
    "rrn-kr": r"\b\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])[-–][1-8]\d{6}\b",
    "phone-kr": r"\b01[016789][-\s]?\d{3,4}[-\s]?\d{4}\b",
    "phone-intl": r"\+\d{1,3}[-\s]?\(?\d{1,4}\)?[-\s]?\d{3,4}[-\s]?\d{3,4}\b",
    "windows-user-path": r"[A-Za-z]:\\+Users\\+[^\s`'\"\\]+",
    "unix-home-path": r"/(?:home|Users)/[A-Za-z0-9._-]+",
    "machine-name": r"\bDESKTOP-[A-Z0-9]{5,}\b",
    "internal-url": r"https?://[\w.-]*\.(?:internal|corp|local|lan)\b[\w./-]*",
    "private-ip": r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b",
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
