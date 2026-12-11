# openweather-d4shsk

Автор: Даниил Шарманов

Репозиторий на GitHub: https://github.com/d4shsk/prog5-lr2

Небольшой Python-пакет для работы с [OpenWeather API](https://openweathermap.org/api). Сделан в рамках ЛР 2 по курсу программирования (5 семестр) с оформлением для публикации на TestPyPI.

## Что внутри

- структура проекта с каталогом `src/` (`src/openweather_client/`);
- клиент `OpenWeatherClient` для получения текущей погоды по городу, по координатам и прогноза (`get_current_weather`, `get_weather_by_coords`, `get_forecast`);
- dataclass `WeatherData` для парсинга ответа API и функции форматирования/перевода температур (`format_weather`, `kelvin_to_celsius`, `celsius_to_fahrenheit`);
- отдельные исключения для ошибок сети, неверного ключа (`401`) и ненайденного города (`404`);
- простая консольная утилита `openweather-cli`;
- сборка через `pyproject.toml` (PEP 517/518), поддержка Python 3.9+, тесты на `pytest` и CI в GitHub Actions на Linux, Windows и macOS.

## Установка

Из TestPyPI:

```bash
pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ openweather-d4shsk
```

Локально из репозитория (для разработки и тестов):

```bash
pip install -e ".[dev]"
```

## Пример использования

```python
from openweather_client import OpenWeatherClient, format_weather

with OpenWeatherClient(api_key="YOUR_API_KEY", units="metric", lang="ru") as client:
    weather = client.get_current_weather("Saint Petersburg")
    print(format_weather(weather))
```

Через консоль:

```bash
openweather-cli "Saint Petersburg" --api-key YOUR_API_KEY
```

Также ключ можно передать через переменную окружения `OPENWEATHER_API_KEY`.

## Тесты и проверка сборки

```bash
pytest --cov=openweather_client --cov-report=term-missing
flake8 src tests
python -m build
twine check dist/*
```

## Публикация на TestPyPI

```bash
python -m build
twine upload --repository testpypi dist/*
```
