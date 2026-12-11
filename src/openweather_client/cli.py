from __future__ import annotations

import argparse
import os
import sys

from .client import OpenWeatherClient
from .exceptions import WeatherError
from .utils import format_weather


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Получить текущую погоду через OpenWeather API")
    parser.add_argument("city", help="Название города (например, Moscow или 'Saint Petersburg')")
    parser.add_argument(
        "--api-key",
        default=os.environ.get("OPENWEATHER_API_KEY", ""),
        help="API-ключ OpenWeather (или переменная окружения OPENWEATHER_API_KEY)",
    )
    parser.add_argument(
        "--units",
        choices=["metric", "imperial", "standard"],
        default="metric",
        help="Система единиц измерения",
    )
    parser.add_argument("--lang", default="ru", help="Язык описания погоды")

    args = parser.parse_args(argv)
    if not args.api_key:
        print("Укажи API-ключ через --api-key или OPENWEATHER_API_KEY", file=sys.stderr)
        return 1

    try:
        with OpenWeatherClient(api_key=args.api_key, units=args.units, lang=args.lang) as client:
            weather = client.get_current_weather(args.city)
        print(format_weather(weather))
        return 0
    except WeatherError as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
