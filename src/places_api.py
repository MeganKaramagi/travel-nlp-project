import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

BASE_URL = "https://places.googleapis.com/v1/places:searchText"


def search_places(query, max_results=5):
    """
    Calls Google Places API and returns top places for a given query.
    """

    url = f"{BASE_URL}?key={API_KEY}&fields=places.displayName,places.formattedAddress,places.rating,places.userRatingCount,places.googleMapsUri,places.location"

    headers = {
        "Content-Type": "application/json"
    }

    body = {
        "textQuery": query
    }

    response = requests.post(url, headers=headers, json=body)

    if response.status_code != 200:
        print("Error:", response.text)
        return []

    data = response.json()

    places = []

    for place in data.get("places", [])[:max_results]:
        location = place.get("location", {})

        places.append({
            "name": place.get("displayName", {}).get("text"),
            "address": place.get("formattedAddress"),
            "rating": place.get("rating"),
            "reviews": place.get("userRatingCount"),
            "maps_link": place.get("googleMapsUri"),
            "latitude": location.get("latitude"),
            "longitude": location.get("longitude")
        })

    return places