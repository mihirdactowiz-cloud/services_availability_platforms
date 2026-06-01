from curl_cffi import requests

HEADERS = {
    "accept": "*/*",
    "content-type": "application/json",
    "origin": "https://www.swiggy.com",
    "referer": "https://www.swiggy.com/instamart",
    "user-agent": "Mozilla/5.0"
}


def get_place_id(address):

    url = "https://www.swiggy.com/dapi/misc/place-autocomplete"

    payload = {
        "input": address,
        "types": []
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload,
        impersonate="chrome124"
    )

    data = response.json()
    places = data.get("data", [])

    if not places:
        return None

    return places[0]["place_id"]


def get_lat_lng(place_id):

    url = "https://www.swiggy.com/dapi/misc/address-recommend"

    payload = {
        "place_id": place_id
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload,
        impersonate="chrome124"
    )

    data = response.json()
    location = data["data"][0]["geometry"]["location"]

    return {
        "lat": location["lat"],
        "lng": location["lng"]
    }


def swiggy_serviceable(address):
    place_id = get_place_id(address)

    if not place_id:
        return False

    coordinates = get_lat_lng(place_id)

    url = "https://www.swiggy.com/api/instamart/home/select-location/v2"

    payload = {
        "data": {
            "lat": coordinates["lat"],
            "lng": coordinates["lng"],
            "address": address,
            "addressId": "",
            "annotation": address,
            "clientId": "INSTAMART-APP"
        }
    }

    response = requests.post(
        url,
        headers=HEADERS,
        json=payload,
        impersonate="chrome124"
    )

    data = response.json()
    cards = (data.get("data", {}).get("cards", []))
    return len(cards) > 0