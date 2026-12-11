from openweather_client import (
    WeatherData,
    celsius_to_fahrenheit,
    format_weather,
    kelvin_to_celsius,
)


def test_kelvin_to_celsius():
    assert kelvin_to_celsius(273.15) == 0.0
    assert kelvin_to_celsius(300.0) == 26.85


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0.0) == 32.0
    assert celsius_to_fahrenheit(100.0) == 212.0


def test_format_weather_metric():
    weather = WeatherData(
        city="Санкт-Петербург",
        country="RU",
        temp=-1.0,
        feels_like=-5.0,
        humidity=80,
        pressure=1010,
        wind_speed=3.5,
        description="небольшой снег",
        units="metric",
    )
    text = format_weather(weather)
    assert "Город: Санкт-Петербург, RU" in text
    assert "-1.0 C" in text
    assert "3.5 м/с" in text
    assert "небольшой снег" in text


def test_format_weather_without_country():
    weather = WeatherData(
        city="London",
        country="",
        temp=68.0,
        feels_like=66.0,
        humidity=50,
        pressure=1012,
        wind_speed=5.0,
        description="clear sky",
        units="imperial",
    )
    text = format_weather(weather)
    assert "Город: London\n" in text
    assert "68.0 F" in text
    assert "миль/ч" in text
