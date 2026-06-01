import uuid
import requests

HEADERS = {
    "accept": "*/*",
    "user-agent": "Mozilla/5.0"
}


def blinkit_serviceable(address):

    session_token = str(uuid.uuid4())

    params = {
        "query": address,
        "lat": "28.413333",
        "lng": "77.072833",
        "session_token": session_token
    }

    response = requests.get(
        "https://blinkit.com/location/autoSuggest",
        headers=HEADERS,
        params=params
    )

    data = response.json()

    suggestions = (
        data.get("ui_data", {})
        .get("suggestions", [])
    )

    if not suggestions:
        return False

    first = suggestions[0]
    place_id = first["meta"]["place_id"]
    title = first["title"]["text"]
    description = first["subtitle"]["text"]

    # LOCATION API
    url = "https://blinkit.com/location/info"

    params = {
        "place_id": place_id,
        "title": title,
        "description": description,
        "is_pin_moved": "false",
        "session_token": session_token
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params
    )

    data = response.json()

    serviceable = (
        data.get("is_serviceable") is True
        or
        data.get("is_available") is True
    )

    return serviceable