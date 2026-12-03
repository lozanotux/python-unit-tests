import requests


def get_location(ip):
    url = f"https://freeipapi.com/api/json/{ip}"
    response = requests.get(url)
    """
    raise_for_status() method returns an HTTPError object if an error
    has occurred during the process. It is used for debugging the requests
    """
    response.raise_for_status()
    data = response.json()
    # ipdb.set_trace()
    return {
        "country": data["countryName"],
        "region": data["regionName"],
        "city": data["cityName"],
    }
