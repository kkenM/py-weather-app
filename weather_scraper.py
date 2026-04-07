import os
import requests
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()


def get_weather_data(city, state, country):
    """
    Takes a city, state, and country string from the form,
    sends a request to WeatherAPI, and returns a dictionary
    of weather data for the results page.
    """

    api_key = os.getenv("WEATHER_API_KEY")

    if not api_key:
        raise ValueError("WEATHER_API_KEY was not found. Check .env file.")

    location = f"{city}, {state}, {country}"

    url = "https://api.weatherapi.com/v1/current.json"

    params = {
        "key": api_key,
        "q": location
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    weather_data = {
        "temp_f": data["current"]["temp_f"],
        "temp_c": data["current"]["temp_c"],
        "condition": data["current"]["condition"]["text"],
        "humidity": data["current"]["humidity"],
        "wind_mph": data["current"]["wind_mph"],
        "wind_kph": data["current"]["wind_kph"],
        "precip_in": data["current"]["precip_in"],
        "precip_mm": data["current"]["precip_mm"],
        "feelslike_f": data["current"]["feelslike_f"],
        "feelslike_c": data["current"]["feelslike_c"],
        "location_name": data["location"]["name"],
        "region": data["location"]["region"],
        "country": data["location"]["country"]
    }

    return weather_data