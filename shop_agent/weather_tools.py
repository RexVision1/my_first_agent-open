# weather_tools.py

import requests

CITY_COORDINATES = {
    "大阪": (34.6937, 135.5023),
    "東京": (35.6762, 139.6503),
    "台北": (25.0330, 121.5654),
    "新竹": (24.8138, 120.9675),
}


def get_weather(city: str) -> dict:
    """透過 Open-Meteo API 查詢指定城市目前的天氣。

    Args:
        city: 城市名稱，例如大阪、東京、台北、新竹。
    """

    if not isinstance(city, str) or not city.strip():
        return {"status": "error", "message": "城市名稱不能為空"}

    city = city.strip()

    if city not in CITY_COORDINATES:
        return {"status": "unsupported_city", "message": f"目前不支援查詢 {city}"}

    latitude, longitude = CITY_COORDINATES[city]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ["temperature_2m", "relative_humidity_2m", "weather_code"],
        "timezone": "auto",
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        current = data.get("current")

        if not isinstance(current, dict):
            return {"status": "error", "message": "API 回傳格式不正確"}

        required = ["temperature_2m", "relative_humidity_2m", "weather_code", "time"]

        if any(current.get(key) is None for key in required):
            return {"status": "error", "message": "天氣資料不完整"}

        return {
            "status": "success",
            "city": city,
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "weather_code": current["weather_code"],
            "observed_at": current["time"],
            "timezone": data.get("timezone"),
            "source": "Open-Meteo",
        }

    except requests.exceptions.Timeout:
        return {"status": "timeout", "message": "API 連線逾時"}

    except requests.exceptions.HTTPError as error:
        return {"status": "http_error", "message": str(error)}

    except requests.exceptions.RequestException:
        return {"status": "network_error", "message": "無法連接天氣 API"}

    except ValueError:
        return {"status": "invalid_json", "message": "API 回傳的資料不是有效 JSON"}
