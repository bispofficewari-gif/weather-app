import requests
import time

def get_weather():
    try:
        print("\nGetting location...")

        lat = 34.8
        lon = 71.9
        city = "Wari, Upper Dir"

        try:
            location = requests.get(
                "https://ipwho.is/",
                timeout=15
            ).json()

            if location.get("success"):
                lat = location["latitude"]
                lon = location["longitude"]
                city = location.get("city") or "Your Location"
        except Exception:
            print("Using default location: Wari, Upper Dir")

        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": lat,
            "longitude": lon,
            "current": (
                "temperature_2m,"
                "apparent_temperature,"
                "relative_humidity_2m,"
                "precipitation,"
                "wind_speed_10m"
            ),
            "timezone": "auto"
        }

        response = requests.get(
            url,
            params=params,
            timeout=20
        )
        response.raise_for_status()
        data = response.json()

        weather = data["current"]

        print("\n========================")
        print("       WEATHER APP")
        print("========================")
        print("Location:", city)
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Feels Like:", weather["apparent_temperature"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Rain:", weather["precipitation"], "mm")
        print("Wind:", weather["wind_speed_10m"], "km/h")
        print("Updated:", weather["time"])
        print("========================")

    except Exception as error:
        print("\nWeather Error:", error)

while True:
    get_weather()
    print("\nNext update in 5 minutes.")
    time.sleep(300)
