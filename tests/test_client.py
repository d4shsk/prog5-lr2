from unittest.mock import MagicMock

import pytest
import requests

from openweather_client import (
    CityNotFoundError,
    InvalidAPIKeyError,
    OpenWeatherClient,
    WeatherAPIError,
)


def _mock_response(status_code=200, json_data=None, text="", json_error=False):
    resp = MagicMock()
    resp.status_code = status_code
    resp.text = text
    if json_error:
        resp.json.side_effect = ValueError("Invalid JSON")
    else:
        resp.json.return_value = json_data or {}
    return resp


SAMPLE_WEATHER = {
    "name": "Санкт-Петербург",
    "sys": {"country": "RU"},
    "main": {
        "temp": -2.5,
        "feels_like": -6.0,
        "humidity": 82,
        "pressure": 1012,
    },
    "wind": {"speed": 4.2},
    "weather": [{"description": "пасмурно"}],
}


def test_empty_api_key_raises():
    with pytest.raises(ValueError):
        OpenWeatherClient("   ")


def test_get_current_weather_success():
    session = MagicMock()
    session.get.return_value = _mock_response(200, SAMPLE_WEATHER)

    client = OpenWeatherClient("test-key", session=session)
    weather = client.get_current_weather("Saint Petersburg")

    assert weather.city == "Санкт-Петербург"
    assert weather.country == "RU"
    assert weather.temp == -2.5
    assert weather.humidity == 82
    assert weather.description == "пасмурно"
    session.get.assert_called_once()


def test_get_current_weather_empty_city():
    client = OpenWeatherClient("test-key", session=MagicMock())
    with pytest.raises(ValueError):
        client.get_current_weather("")


def test_get_weather_by_coords():
    session = MagicMock()
    session.get.return_value = _mock_response(200, SAMPLE_WEATHER)

    with OpenWeatherClient("test-key", session=session) as client:
        weather = client.get_weather_by_coords(59.93, 30.31)

    assert weather.city == "Санкт-Петербург"
    called_params = session.get.call_args.kwargs["params"]
    assert called_params["lat"] == 59.93
    assert called_params["lon"] == 30.31


def test_get_forecast():
    session = MagicMock()
    session.get.return_value = _mock_response(200, {"list": [{"dt": 1}, {"dt": 2}]})

    client = OpenWeatherClient("test-key", session=session)
    items = client.get_forecast("Moscow", count=2)
    assert len(items) == 2

    with pytest.raises(ValueError):
        client.get_forecast("Moscow", count=0)
    with pytest.raises(ValueError):
        client.get_forecast("   ", count=2)


def test_invalid_api_key_401():
    session = MagicMock()
    session.get.return_value = _mock_response(401, text="Invalid API key")

    client = OpenWeatherClient("bad-key", session=session)
    with pytest.raises(InvalidAPIKeyError) as exc_info:
        client.get_current_weather("Moscow")
    assert exc_info.value.status_code == 401


def test_city_not_found_404():
    session = MagicMock()
    session.get.return_value = _mock_response(404, text="city not found")

    client = OpenWeatherClient("test-key", session=session)
    with pytest.raises(CityNotFoundError) as exc_info:
        client.get_current_weather("NoSuchCity123")
    assert exc_info.value.status_code == 404


def test_server_error_500():
    session = MagicMock()
    session.get.return_value = _mock_response(500, text="server error")

    client = OpenWeatherClient("test-key", session=session)
    with pytest.raises(WeatherAPIError) as exc_info:
        client.get_current_weather("Moscow")
    assert exc_info.value.status_code == 500


def test_network_error():
    session = MagicMock()
    session.get.side_effect = requests.ConnectionError("no internet")

    client = OpenWeatherClient("test-key", session=session)
    with pytest.raises(WeatherAPIError):
        client.get_current_weather("Moscow")


def test_invalid_json_response():
    session = MagicMock()
    session.get.return_value = _mock_response(200, json_error=True)

    client = OpenWeatherClient("test-key", session=session)
    with pytest.raises(WeatherAPIError):
        client.get_current_weather("Moscow")


def test_context_manager_closes_owned_session():
    with OpenWeatherClient("test-key") as client:
        assert client.session is not None
