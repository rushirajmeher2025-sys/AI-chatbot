import json
import re
import os
from pathlib import Path

# Load basic intents and example keywords
def load_intents():
    """Load intents from data/intents.json file."""
    try:
        # Get the project root directory (parent of chatbot directory)
        current_dir = Path(__file__).parent
        project_root = current_dir.parent
        intents_file = project_root / "data" / "intents.json"
        
        # Use utf-8-sig to handle potential BOM in Windows-created files
        with open(intents_file, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception as e:
        print(f"Warning: Could not load intents.json: {e}")
        # Return robust defaults so chatbot still recognizes common intents
        return {
            "greeting": {"keywords": ["hello", "hi", "hey", "namaste"], "examples": []},
            "weather": {"keywords": ["weather", "forecast", "temperature", "rain", "raining", "hot", "cold"], "examples": []},
            "news": {"keywords": ["news", "headline", "headlines", "update", "updates"], "examples": []},
            "fallback": {"keywords": [], "examples": []}
        }

INTENTS = load_intents()

def detect_intent(text):
    text = text.lower()
    # Treat 'forecast' or 'for next N days' as weather queries
    if "forecast" in text or re.search(r"\bfor\s+next\s+\d+\s+days?\b", text):
        return "weather"
    # Simple keyword matching for demo
    for intent, entry in INTENTS.items():
        for kw in entry["keywords"]:
            if re.search(rf"\b{kw}\b", text):
                return intent
    return "fallback"


# ------------------------
# Simple entity extraction
# ------------------------
_CITY_STOP_BOUNDARY = re.compile(r"[\?\.,!]|\b(today|now|please|right now|currently)\b", re.I)

def _clean_phrase(phrase: str) -> str:
    # Keep letters, spaces, and hyphens; collapse whitespace
    cleaned = re.sub(r"[^A-Za-z\s\-]", " ", phrase)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned

def extract_city(text: str) -> str | None:
    """Extract a likely city name from text.
    Heuristics only: looks for phrases after 'in/at/for' or before 'weather/temperature'.
    """
    # 1) after preposition
    m = re.search(r"\b(?:in|at|for)\s+([A-Za-z][A-Za-z\s\-]{2,40})", text, flags=re.I)
    if m:
        candidate = _CITY_STOP_BOUNDARY.split(m.group(1))[0]
        candidate = _clean_phrase(candidate)
        if candidate:
            return candidate.title()
    # 2) before keyword
    m = re.search(r"([A-Za-z][A-Za-z\s\-]{2,40})\s+(?:weather|temperature)", text, flags=re.I)
    if m:
        candidate = _CITY_STOP_BOUNDARY.split(m.group(1))[0]
        candidate = _clean_phrase(candidate)
        if candidate:
            return candidate.title()
    return None

def extract_topic(text: str) -> str | None:
    """Extract a news topic from text.
    Handles 'news about X', 'X news', defaults to 'general' for broad queries.
    """
    # Filter out common filler words
    filler_words = {"tell", "me", "show", "get", "give", "the", "some", "about", "a", "an"}
    
    # news about/on/regarding X
    m = re.search(r"news\s+(?:about|on|regarding)\s+([A-Za-z][A-Za-z\s\-]{2,40})", text, flags=re.I)
    if m:
        topic = _CITY_STOP_BOUNDARY.split(m.group(1))[0]
        topic = _clean_phrase(topic)
        # Remove filler words
        words = [w for w in topic.lower().split() if w not in filler_words]
        if words:
            return " ".join(words)
    
    # X news (but not "tell me news", "show me news")
    m = re.search(r"\b([A-Za-z][A-Za-z\s\-]{1,20})\s+news\b", text, flags=re.I)
    if m:
        topic = _CITY_STOP_BOUNDARY.split(m.group(1))[0]
        topic = _clean_phrase(topic)
        words = [w for w in topic.lower().split() if w not in filler_words]
        if words and len(words) <= 3:  # Only accept short, meaningful topics
            return " ".join(words)
    
    # Default to general/top headlines if just "news" or "tell me news" etc.
    if re.search(r"\b(news|headlines?|updates?)\b", text, flags=re.I):
        return "general"
    
    return None

def parse_entities(text: str, intent: str) -> dict:
    """Parse simple entities based on detected intent.
    Returns a dict like {"city": "Mumbai"} or {"topic": "cricket"}.
    """
    entities: dict[str, str] = {}
    if intent == "weather":
        city = extract_city(text)
        if city:
            entities["city"] = city
    elif intent == "news":
        topic = extract_topic(text)
        if topic:
            entities["topic"] = topic
    return entities
