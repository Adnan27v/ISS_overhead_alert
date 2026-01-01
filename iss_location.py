import requests

def get_iss_position():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")

    data = response.json()

    longitude = data["iss_position"]["longitude"]
    latitude = data["iss_position"]["latitude"]

    position = {
        "longitude": longitude, 
        "latitude": latitude,
    }

    return position
