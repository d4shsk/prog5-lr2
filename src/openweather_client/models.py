from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class WeatherData:
    city: str
    country: str
    temp: float
    feels_like: float
    humidity: int
    pressure: int
    wind_speed: float
    description: str
    units: str = "metric"

    @classmethod
    def from_api_response(cls, payload: dict[str, Any], units: str = "metric") -> WeatherData:
        main = payload.get("main", {})
        wind = payload.get("wind", {})
        sys_info = payload.get("sys", {})
        weather_list = payload.get("weather") or [{}]

        return cls(
            city=payload.get("name", ""),
            country=sys_info.get("country", ""),
            temp=float(main.get("temp", 0.0)),
            feels_like=float(main.get("feels_like", 0.0)),
            humidity=int(main.get("humidity", 0)),
            pressure=int(main.get("pressure", 0)),
            wind_speed=float(wind.get("speed", 0.0)),
            description=str(weather_list[0].get("description", "")),
            units=units,
        )
