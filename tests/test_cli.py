from unittest.mock import patch

from openweather_client import WeatherAPIError, WeatherData
from openweather_client.cli import main


def test_cli_missing_api_key(monkeypatch, capsys):
    monkeypatch.delenv("OPENWEATHER_API_KEY", raising=False)
    code = main(["Moscow"])
    assert code == 1
    assert "API-ключ" in capsys.readouterr().err


def test_cli_success(capsys):
    sample = WeatherData(
        city="Moscow",
        country="RU",
        temp=10.0,
        feels_like=8.5,
        humidity=70,
        pressure=1015,
        wind_speed=2.0,
        description="ясно",
    )
    with patch("openweather_client.cli.OpenWeatherClient.get_current_weather", return_value=sample):
        code = main(["Moscow", "--api-key", "fake-key"])

    assert code == 0
    assert "Город: Moscow, RU" in capsys.readouterr().out


def test_cli_api_error(capsys):
    with patch(
        "openweather_client.cli.OpenWeatherClient.get_current_weather",
        side_effect=WeatherAPIError("Ошибка API"),
    ):
        code = main(["Moscow", "--api-key", "fake-key"])

    assert code == 1
    assert "Ошибка API" in capsys.readouterr().err
