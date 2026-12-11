from openweather_client import WeatherData


def test_from_api_response_full():
    payload = {
        "name": "Москва",
        "sys": {"country": "RU"},
        "main": {
            "temp": 15.4,
            "feels_like": 14.0,
            "humidity": 60,
            "pressure": 1015,
        },
        "wind": {"speed": 3.1},
        "weather": [{"description": "ясно"}],
    }
    weather = WeatherData.from_api_response(payload, units="metric")

    assert weather.city == "Москва"
    assert weather.country == "RU"
    assert weather.temp == 15.4
    assert weather.feels_like == 14.0
    assert weather.humidity == 60
    assert weather.pressure == 1015
    assert weather.wind_speed == 3.1
    assert weather.description == "ясно"
    assert weather.units == "metric"


def test_from_api_response_empty():
    weather = WeatherData.from_api_response({})
    assert weather.city == ""
    assert weather.country == ""
    assert weather.temp == 0.0
    assert weather.description == ""
