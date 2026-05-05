from collections import Counter
from src.query_builder import extract_interests


DESTINATION_TAGS = {
    "Bali, Indonesia": ["beach", "scenery", "relaxation", "food", "culture"],
    "Phuket, Thailand": ["beach", "nightlife", "food", "adventure", "scenery"],
    "Santorini, Greece": ["beach", "romantic", "scenery", "luxury"],
    "Tulum, Mexico": ["beach", "nightlife", "culture", "relaxation"],
    "Dubai, United Arab Emirates": ["luxury", "shopping", "rooftop", "nightlife"],
    "Barcelona, Spain": ["beach", "food", "culture", "nightlife", "scenery"],
    "Lisbon, Portugal": ["food", "culture", "scenery", "budget", "beach"],
    "Palawan, Philippines": ["beach", "scenery", "adventure", "relaxation"],
    "Cancun, Mexico": ["beach", "nightlife", "family", "relaxation"],
    "Amalfi Coast, Italy": ["romantic", "scenery", "food", "luxury", "beach"],
}


def rank_destinations(user_text: str, limit: int = 5, offset: int = 0) -> list[dict]:
    """
    Ranks destinations based on how well their tags match the user's interests.
    The offset allows the app to regenerate and show the next best options.
    """

    interests = extract_interests(user_text)
    scored_destinations = []

    for destination, tags in DESTINATION_TAGS.items():
        score = 0
        matched_tags = []

        for interest in interests:
            if interest in tags:
                score += 2
                matched_tags.append(interest)

        for tag in tags:
            if tag in interests:
                score += 1

        if score > 0:
            scored_destinations.append({
                "destination": destination,
                "score": score,
                "matched_interests": list(set(matched_tags)),
                "reason": build_reason(destination, matched_tags)
            })

    scored_destinations = sorted(
        scored_destinations,
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_destinations[offset:offset + limit]


def build_reason(destination: str, matched_tags: list[str]) -> str:
    if not matched_tags:
        return f"{destination} is a general travel match based on your request."

    readable_tags = ", ".join(matched_tags)
    return f"{destination} matches your interest in {readable_tags}."


def get_next_destinations(user_text: str, current_offset: int, limit: int = 5):
    """
    Used for the regenerate button.
    Shows the next set of destination recommendations.
    """

    next_offset = current_offset + limit
    results = rank_destinations(user_text, limit=limit, offset=next_offset)

    if not results:
        next_offset = 0
        results = rank_destinations(user_text, limit=limit, offset=0)

    return results, next_offset