import requests

SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查询制定城市的当前天气，包括气温和风速",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "城市名，支持中文，如'北京'、'上海'",
                },
            },
            "required": ["city"],
        },
    },
}

def get_weater(city: str) -> str:
    """查询制定城市的当前天气"""
    # 1. 地理编码：城市名 -> 经纬度
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name":city,"count": 1,"language":"zh"},
        timeout=10,
    ).json()
    if not geo.get("results"):
        return f"未找到城市: {city}"
    loc = geo["results"][0]

    # 2. 查询当前天气
    data = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": loc["latitude"],
            "longitude": loc["longitude"],
            "current_weather": True,
        },
        timeout=10,
    ).json()["current_weather"]

    return (
        f"{loc['name']}当前天气：气温 {data['temperature']}°C，"
        f"风速 {data['windspeed']} km/h"
    )