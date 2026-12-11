from __future__ import annotations

from .models import WeatherData


def kelvin_to_celsius(temp_k: float) -> float:
    return round(temp_k - 273.15, 2)


def celsius_to_fahrenheit(temp_c: float) -> float:
    return round(temp_c * 9 / 5 + 32, 2)


def format_weather(weather: WeatherData) -> str:
    unit_map = {
        "metric": ("C", "м/с"),
        "imperial": ("F", "миль/ч"),
        "standard": ("K", "м/с"),
    }
    temp_unit, wind_unit = unit_map.get(weather.units, ("C", "м/с"))
    location = f"{weather.city}, {weather.country}" if weather.country else weather.city

    lines = [
        f"Город: {location}",
        f"Температура: {weather.temp} {temp_unit} (ощущается как {weather.feels_like} {temp_unit})",
        f"Влажность: {weather.humidity}%",
        f"Давление: {weather.pressure} гПа",
        f"Ветер: {weather.wind_speed} {wind_unit}",
        f"Погода: {weather.description}",
    ]
    return "\n".join(lines)
