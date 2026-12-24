"""Rule-based Telugu (Roman + script) / English parser. Gemini optional on top."""
import re
from .models import ParsedItem, ParsedRequest

SYNONYMS = {
    "milk": ["milk", "paalu", "palu", "పాలు"],
    "eggs": ["eggs", "egg", "gudlu", "guddlu", "గుడ్లు"],
    "bread": ["bread", "బ్రెడ్"],
    "rice": ["rice", "biyyam", "బియ్యం"],
    "cooking oil": ["cooking oil", "oil", "nune", "నూనె"],
    "sugar": ["sugar", "chakkera", "చక్కెర"],
    "atta": ["atta", "pindi", "పిండి"],
    "tomato": ["tomato", "tamata", "టమాటా"],
    "onion": ["onion", "ullipaya", "ఉల్లిపాయ"],
    "curd": ["curd", "perugu", "పెరుగు"],
}
DEFAULTS = {"milk": (1, "litre"), "eggs": (12, "pieces"), "bread": (1, "pack"),
            "rice": (5, "kg"), "cooking oil": (1, "litre"), "sugar": (1, "kg"),
            "atta": (5, "kg"), "tomato": (1, "kg"), "onion": (1, "kg"), "curd": (1, "pack")}

def parse(text: str) -> ParsedRequest:
    low = text.lower()
    budget = None
    m = re.search(r"(?:under|below|₹|rs\.?)\s*₹?\s*(\d[\d,]*)", low) or \
        re.search(r"(\d[\d,]*)\s*(?:lopu|లోపు)", low)
    if m:
        budget = float(m.group(1).replace(",", ""))
    items = []
    for canonical, words in SYNONYMS.items():
        for w in words:
            idx = low.find(w)
            if idx >= 0:
                qty, unit = DEFAULTS[canonical]
                before = low[max(0, idx - 18):idx]
                qm = re.search(r"(\d+(?:\.\d+)?)\s*(litre|liter|l|kg|dozen|pieces?)?\s*$", before.strip() + " ")
                if qm:
                    qty = float(qm.group(1))
                    if qm.group(2):
                        unit = {"l": "litre", "liter": "litre"}.get(qm.group(2), qm.group(2))
                        if unit == "dozen":
                            qty, unit = qty * 12, "pieces"
                items.append(ParsedItem(name=canonical, quantity=qty, unit=unit))
                break
    telugu = any(w in low for words in SYNONYMS.values() for w in words if not w.isascii()) \
        or any(w in low for w in ["paalu", "gudlu", "biyyam", "nune", "lopu", "kavali"])
    clarification = None
    if not items:
        clarification = "Emi kavalo cheppandi / Please tell me what you need, e.g. '1 litre milk, 12 eggs under 500'."
    return ParsedRequest(items=items, budget=budget,
                         language="telugu" if telugu else "english",
                         clarification=clarification)
