# Categorized keyword map — each category maps to its violation keywords
VIOLATION_CATEGORIES = {
    'Abusive Language': {
        'fuck', 'shit', 'bitch', 'bastard', 'asshole', 'damn', 'crap',
        'idiot', 'moron', 'stupid', 'dumb', 'loser', 'jerk', 'prick',
        'dick', 'cock', 'cunt', 'whore', 'slut', 'faggot', 'retard',
    },
    'Sexual Content': {
        'porn', 'pornography', 'nude', 'naked', 'sex', 'sexual',
        'nsfw', 'xxx', 'erotic', 'orgasm', 'masturbat', 'boobs',
        'penis', 'vagina', 'genitals', 'intercourse',
    },
    'Harassment': {
        'harass', 'bully', 'stalk', 'threaten', 'intimidat',
        'humiliat', 'degrad', 'shame', 'mock', 'taunt',
    },
    'Hate Speech': {
        'nigger', 'nigga', 'chink', 'spic', 'kike', 'raghead',
        'racist', 'racism', 'bigot', 'nazi', 'white supremacy',
        'hate crime', 'slur',
    },
    'Violence': {
        'kill', 'murder', 'stab', 'shoot', 'attack', 'assault',
        'beat', 'torture', 'gore', 'blood', 'weapon', 'gun', 'knife',
        'bomb', 'explode', 'massacre', 'genocide',
    },
    'Self-Harm': {
        'suicide', 'self-harm', 'cut myself', 'kill myself',
        'end my life', 'overdose',
    },
    'Terrorism': {
        'terrorist', 'terrorism', 'jihad', 'isis', 'al-qaeda',
        'extremist', 'radicalize',
    },
    'Spam / Scam': {
        'spam', 'scam', 'phishing', 'fake', 'fraud', 'clickbait',
        'buy now', 'free money', 'lottery', 'winner',
    },
}

# Flat blocked set for fast O(1) lookup
BLOCKED_KEYWORDS = {kw for words in VIOLATION_CATEGORIES.values() for kw in words}


def keyword_check(text: str) -> list:
    """Return list of matched keywords (flat, for backward compat)."""
    words = set(text.lower().split())
    return sorted(words & BLOCKED_KEYWORDS)


def classify_violations(text: str) -> dict:
    """
    Returns {
        'categories': ['Abusive Language', 'Harassment', ...],
        'keyword_hits': ['fuck', 'threaten', ...],
        'reason': 'Abusive Language, Harassment detected'
    }
    """
    lower = text.lower()
    words = set(lower.split())

    matched_categories = []
    matched_keywords   = []

    for category, keywords in VIOLATION_CATEGORIES.items():
        hits = []
        for kw in keywords:
            # support multi-word phrases
            if ' ' in kw:
                if kw in lower:
                    hits.append(kw)
            else:
                if kw in words:
                    hits.append(kw)
        if hits:
            matched_categories.append(category)
            matched_keywords.extend(hits)

    if not matched_categories:
        return {'categories': [], 'keyword_hits': [], 'reason': ''}

    reason = ', '.join(matched_categories) + ' detected'
    return {
        'categories':   matched_categories,
        'keyword_hits': sorted(set(matched_keywords)),
        'reason':       reason,
    }
