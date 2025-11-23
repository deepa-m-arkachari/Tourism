import re

def detect_intent(user_text: str):
    """Return intents set('weather','places')."""
    text = user_text.lower()
    intents = set()
    weather_words = ['temperature','weather','temp','rain','forecast','precipitation']
    places_words = ['place','visit','places','attraction','attractions','sights','things to do','visit']
    if any(w in text for w in weather_words):
        intents.add('weather')
    if any(w in text for w in places_words):
        intents.add('places')
    # If user explicitly uses 'and' connecting place and weather, or asks generic planning, include both
    if ' and ' in text or 'both' in text or 'also' in text or ('plan' in text and 'trip' in text):
        intents.update({'weather','places'})
    return intents

def extract_place(user_text: str):
    """Improved heuristics to extract place names from user text.
    Looks for patterns 'to <Place>', 'in <Place>', 'visit <Place>' or falls back to proper-noun phrase heuristics.
    """
    text = user_text.strip()
    # patterns
    patterns = [
        r"(?:going to|go to|to)\s+([A-Za-z .'-]+)(?:\?|\.|,|$)",
        r"(?:in|at|from)\s+([A-Za-z .'-]+)(?:\?|\.|,|$)",
        r"visit(?:ing)?\s+([A-Za-z .'-]+)(?:\?|\.|,|$)",
    ]
    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m:
            place = m.group(1).strip()
            # remove trailing polite words
            place = re.sub(r"\b(please|thanks|thank you)\b", '', place, flags=re.IGNORECASE).strip()
            return place
    # fallback: try to return the last 2-3 capitalized tokens (naive proper noun extraction)
    tokens = text.split()
    caps = [t for t in tokens if t and (t[0].isupper() or t.lower()=='mumbai' or t.lower()=='bangalore')]
    if caps:
        # return last couple capitalized words
        candidate = ' '.join(caps[-3:]).strip('.,!?')
        return candidate
    # final fallback: return last token
    return tokens[-1].strip('.,!?') if tokens else text
