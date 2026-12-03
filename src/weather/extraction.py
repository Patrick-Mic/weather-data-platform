# Libraries
import requests

# CONSTANTS (for now)
URL_METEO_API = "https://archive-api.open-meteo.com/v1/archive"
params = {"latitude": "51.9225", "longitude": "4.4792", "start_date": "1940-01-01", "end_date": "2026-01-01", "timezone": "Europe/Amsterdam", "daily": ["temperature_2m_max", "temperature_2m_min", "apparent_temperature_max", "apparent_temperature_min", "precipitation_sum", "rain_sum", "snowfall_sum", "precipitation_hours", "wind_speed_10m_max", "wind_gusts_10m_max"]}
test_params = {
    "latitude": "51.9225",
    "longitude": "4.4792",
    "start_date": "2025-01-01",
    "end_date": "2025-01-07",
    "timezone": "Europe/Amsterdam",
    "daily": ["temperature_2m_max"]
}
# extraction function

def fetch_weather_data(api_url, weather_params): 

    try:
        # API communication
        response = requests.get(api_url, params=weather_params, timeout=30)

        # testing if all is fine
        response.raise_for_status()
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: {e}. Try it again later!")
        raise
    except requests.exceptions.ConnectionError as e:
        print(f"connection error: {e}")
        raise
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            print(f"HTTP {e}: exceeded daily API limit")
        else:
            print(f"Request error: {e}")
        raise

    # parse response
    parsed_response = response.json()

    return parsed_response

weather_data = fetch_weather_data(URL_METEO_API, test_params)
print(weather_data.keys())
print(weather_data["daily"].keys())
print(len(weather_data["daily"]["time"]))
print(weather_data["daily"]["time"][:5])