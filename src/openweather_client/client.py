from __future__ import annotations

from typing import Any

import requests

from .exceptions import CityNotFoundError, InvalidAPIKeyError, WeatherAPIError
from .models import WeatherData


class OpenWeatherClient:
    BASE_URL = "https://api.openweathermap.org/data/2.5"

    def __init__(
        self,
        api_key: str,
        units: str = "metric",
        lang: str = "ru",
        timeout: float = 10.0,
        session: requests.Session | None = None,
    ):
        if not api_key or not api_key.strip():
            raise ValueError("API-ключ не должен быть пустым")
        self.api_key = api_key.strip()
        self.units = units
        self.lang = lang
        self.timeout = timeout
        self._owns_session = session is None
        self.session = session or requests.Session()

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def __enter__(self) -> OpenWeatherClient:
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()

    def _request(self, endpoint: str, params: dict[str, Any]) -> dict[str, Any]:
        full_params = {
            "appid": self.api_key,
            "units": self.units,
            "lang": self.lang,
            **params,
        }
        url = f"{self.BASE_URL}/{endpoint}"

        try:
            response = self.session.get(url, params=full_params, timeout=self.timeout)
        except requests.RequestException as err:
            raise WeatherAPIError(f"Ошибка сети при запросе к OpenWeather: {err}") from err

        if response.status_code == 401:
            raise InvalidAPIKeyError("Неверный API-ключ OpenWeather", status_code=401)
        if response.status_code == 404:
            raise CityNotFoundError("Город или локация не найдены", status_code=404)
        if response.status_code >= 400:
            raise WeatherAPIError(
                f"API вернул ошибку {response.status_code}: {response.text}",
                status_code=response.status_code,
            )

        try:
            return response.json()
        except ValueError as err:
            raise WeatherAPIError("Не удалось разобрать JSON из ответа API") from err

    def get_current_weather(self, city: str) -> WeatherData:
        if not city or not city.strip():
            raise ValueError("Название города не должно быть пустым")
        data = self._request("weather", {"q": city.strip()})
        return WeatherData.from_api_response(data, units=self.units)

    def get_weather_by_coords(self, lat: float, lon: float) -> WeatherData:
        data = self._request("weather", {"lat": lat, "lon": lon})
        return WeatherData.from_api_response(data, units=self.units)

    def get_forecast(self, city: str, count: int = 5) -> list[dict[str, Any]]:
        if not city or not city.strip():
            raise ValueError("Название города не должно быть пустым")
        if count <= 0:
            raise ValueError("Параметр count должен быть больше 0")
        data = self._request("forecast", {"q": city.strip(), "cnt": count})
        return data.get("list", [])
