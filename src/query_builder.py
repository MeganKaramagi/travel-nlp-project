DESTINATION_CANDIDATES = [
    "Bali, Indonesia",
    "Phuket, Thailand",
    "Santorini, Greece",
    "Tulum, Mexico",
    "Dubai, United Arab Emirates",
    "Barcelona, Spain",
    "Lisbon, Portugal",
    "Palawan, Philippines",
    "Cancun, Mexico",
    "Amalfi Coast, Italy"
]


def extract_interests(user_text: str) -> list[str]:
    text = user_text.lower()
    interests = []

    keyword_map = {
        "beach": ["beach", "beaches", "coast", "island", "ocean", "sea"],
        "rooftop": ["rooftop", "sky bar", "views", "view"],
        "scenery": ["scenery", "scenic", "beautiful", "nature", "landscape"],
        "food": ["food", "restaurant", "cuisine", "eat", "dining"],
        "culture": ["culture", "temple", "museum", "history", "local"],
        "adventure": ["hiking", "adventure", "outdoor", "trail"],
        "nightlife": ["nightlife", "club", "bar", "music", "party"],
        "shopping": ["shopping", "mall", "market", "luxury"],
        "family": ["family", "kids", "children"],
        "romantic": ["romantic", "honeymoon", "couple"]
    }

    for interest, keywords in keyword_map.items():
        if any(word in text for word in keywords):
            interests.append(interest)

    if not interests:
        interests.append("sightseeing")

    return interests


def build_discovery_queries(user_text: str, candidates=None) -> list[dict]:
    """
    Builds search queries across multiple destinations.
    This is used before the user chooses a destination.
    """

    if candidates is None:
        candidates = DESTINATION_CANDIDATES

    interests = extract_interests(user_text)
    queries = []

    for destination in candidates:
        for interest in interests:
            if interest == "rooftop":
                query = f"best rooftop bars with views in {destination}"
            elif interest == "beach":
                query = f"best beaches in {destination}"
            elif interest == "scenery":
                query = f"most scenic places in {destination}"
            else:
                query = f"best {interest} places in {destination}"

            queries.append({
                "destination": destination,
                "interest": interest,
                "query": query
            })

    return queries


def build_itinerary_queries(destination: str, user_text: str) -> list[str]:
    """
    Builds focused queries after the user chooses a destination.
    """

    interests = extract_interests(user_text)
    queries = []

    for interest in interests:
        if interest == "rooftop":
            queries.append(f"best rooftop bars with views in {destination}")
        elif interest == "beach":
            queries.append(f"best beaches in {destination}")
        elif interest == "scenery":
            queries.append(f"most scenic places in {destination}")
        else:
            queries.append(f"best {interest} places in {destination}")

    return queries