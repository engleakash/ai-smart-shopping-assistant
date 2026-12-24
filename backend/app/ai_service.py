"""Gemini optional: if GEMINI_API_KEY in .env, could enhance parsing.
MVP safely falls back to rule parser; never sends payment/password data."""
import os
from .nlp import parse

def parse_request(text: str):
    # Gemini hook intentionally optional; rule parser is the tested MVP path.
    _ = os.getenv("GEMINI_API_KEY")  # read from env only, never hardcode
    return parse(text)
