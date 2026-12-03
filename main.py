import threading
import requests

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class WeatherApp(App):
    def build(self):
        self.title = "Weather App"

        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=15
        )

        self.title_label = Label(
            text="WEATHER APP",
            font_size="28sp",
            bold=True
        )
        layout.add_widget(self.title_label)

        self.weather_label = Label(
            text="Loading weather...",
            font_size="20sp",
            halign="center"
        )
        self.weather_label.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        layout.add_widget(self.weather_label)

        refresh_button = Button(
            text="Refresh Weather",
            size_hint_y=None,
            height=60
        )
        refresh_button.bind(
            on_press=lambda instance: self.refresh()
        )
        layout.add_widget(refresh_button)

        Clock.schedule_once(
            lambda dt: self.refresh(), 1
        )
        Clock.schedule_interval(
            lambda dt: self.refresh(), 300
        )

        return layout

    def refresh(self):
        self.weather_label.text = "Getting weather..."
        threading.Thread(
            target=self.fetch_weather,
            daemon=True
        ).start()

    def fetch_weather(self):
        try:
            location = "Wari, Upper Dir"
            lat, lon = 34.8, 71.9

            try:
                response = requests.get(
                    "https://ipwho.is/",
                    timeout=15
                )
                result = response.json()

                if result.get("success"):
                    lat = result["latitude"]
                    lon = result["longitude"]
                    location = result.get("city") or location
            except Exception:
                pass

            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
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
                },
                timeout=20
            )
            response.raise_for_status()
            weather = response.json()["current"]

            message = (
                f"Location: {location}\n\n"
                f"Temperature: {weather['temperature_2m']} °C\n"
                f"Feels Like: {weather['apparent_temperature']} °C\n"
                f"Humidity: {weather['relative_humidity_2m']} %\n"
                f"Rain: {weather['precipitation']} mm\n"
                f"Wind: {weather['wind_speed_10m']} km/h\n\n"
                f"Updated: {weather['time']}"
            )

        except Exception as error:
            message = f"Weather Error:\n{error}"

        Clock.schedule_once(
            lambda dt: self.show_weather(message), 0
        )

    def show_weather(self, message):
        self.weather_label.text = message


if __name__ == "__main__":
    WeatherApp().run()
