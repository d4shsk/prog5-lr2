from __future__ import annotations


class WeatherError(Exception):
    pass


class WeatherAPIError(WeatherError):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


class InvalidAPIKeyError(WeatherAPIError):
    pass


class CityNotFoundError(WeatherAPIError):
    pass
