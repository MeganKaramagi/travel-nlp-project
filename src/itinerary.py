from src.query_builder import build_itinerary_queries
from src.places_api import search_places

TIME_SLOTS = ["Morning", "Afternoon", "Evening"]


def build_itinerary(user_text: str, destination: str, days: int = 3, people: int = 1):
    """
    Builds a simple day by day itinerary using real places from Google Places API.
    """

    queries = build_itinerary_queries(destination, user_text)

    all_places = []

    for query in queries:
        results = search_places(query, max_results=10)
        all_places.extend(results)

    unique_places = remove_duplicates(all_places)

    itinerary = []
    place_index = 0

    for day in range(1, days + 1):
        day_plan = {
            "day": day,
            "activities": []
        }

        for slot in TIME_SLOTS:
            if place_index >= len(unique_places):
                continue

            place = unique_places[place_index]

            day_plan["activities"].append({
                "time": slot,
                "place": place["name"],
                "address": place["address"],
                "rating": place["rating"],
                "reviews": place["reviews"],
                "maps_link": place["maps_link"],
                "latitude": place.get("latitude"),
                "longitude": place.get("longitude"),
                "estimated_cost_per_person": estimate_activity_cost(user_text)
            })

            place_index += 1

        itinerary.append(day_plan)

    total_cost = calculate_total_cost(itinerary, people)

    return {
        "destination": destination,
        "days": days,
        "people": people,
        "itinerary": itinerary,
        "estimated_total_cost": total_cost
    }


def remove_duplicates(places):
    seen = set()
    unique = []

    for place in places:
        name = place.get("name")

        if name and name not in seen:
            seen.add(name)
            unique.append(place)

    return unique


def estimate_activity_cost(user_text: str) -> int:
    text = user_text.lower()

    if any(word in text for word in ["luxury", "upscale", "fine dining"]):
        return 100

    if any(word in text for word in ["cheap", "budget", "affordable", "low"]):
        return 25

    return 50


def calculate_total_cost(itinerary_data, people: int) -> int:
    total = 0

    for day in itinerary_data:
        for activity in day["activities"]:
            total += activity["estimated_cost_per_person"] * people

    return total