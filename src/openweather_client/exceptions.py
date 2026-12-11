from __future__ import annotations


class WeatherError(Exception):
    """Базовое исключение пакета."""


class WeatherAPIError(WeatherError):
    """Ошибка при обращении к OpenWeather API."""

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class InvalidAPIKeyError(WeatherAPIError):
    """Неверный или неактивный API-ключ (код 401)."""


class CityNotFoundError(WeatherAPIError):
    """Город не найден (код 404)."""
