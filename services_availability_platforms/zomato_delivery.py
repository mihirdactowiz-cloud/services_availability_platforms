import requests

HEADERS = {
    "accept": "*/*",
    "content-type": "application/json",
    "user-agent": "Mozilla/5.0"
}


def zomato_serviceable(address):

    # LOCATION SEARCH
    url = "https://www.zomato.com/webroutes/location/search"

    payload = {
        "location": address
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    data = response.json()
    suggestions = data.get("locationSuggestions", [])

    if not suggestions:
        return False

    first = suggestions[0]
    place = first.get("place", {})


    # LOCATION DETAIL
    url = "https://www.zomato.com/webroutes/location/details"

    payload = {
        "placeId": place.get("place_id"),
        "lat": place.get("latitude"),
        "lon": place.get("longitude")
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload
    )

    data = response.json()
    details = data.get("locationDetails", {})
    return details.get("o2Serviceable", False)