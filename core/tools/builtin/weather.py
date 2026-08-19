# -*- coding: utf-8 -*-
"""天气查询工具：基于 Open-Meteo 免费API（无需key）。"""

import requests

SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查询指定城市的天气，默认返回当前天气，可指定天数返回未来多天预报",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "城市名，支持中文，如'北京'、'上海'",
                },
                "days": {
                    "type": "integer",
                    "description": "查询未来几天，1 表示只看当前天气，范围 1-7，默认 1",
                },
            },
            "required": ["city"],
        },
    },
}


def get_weather(city: str, days: int = 1) -> str:
    """查询指定城市的天气。days=1 返回当前天气，days>1 返回多天预报。"""
    days = max(1, min(days, 7))  # 钳制在 1-7，防止模型乱传

    # 1. 地理编码：城市名 -> 经纬度
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1, "language": "zh"},
        timeout=10,
    ).json()
    if not geo.get("results"):
        return f"未找到城市：{city}"
    loc = geo["results"][0]

    # 2. 请求天气：current_weather + daily 预报一次拿到
    data = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": loc["latitude"],
            "longitude": loc["longitude"],
            "current_weather": True,
            "daily": "weathercode,temperature_2m_max,temperature_2m_min",
            "forecast_days": days,
            "timezone": "auto",
        },
        timeout=10,
    ).json()

    # 3. 组装结果
    lines = [f"{loc['name']}天气："]
    cur = data["current_weather"]
    lines.append(f"  当前：{cur['temperature']}°C，风速 {cur['windspeed']} km/h")

    daily = data.get("daily", {})
    if days > 1:
        for i, date in enumerate(daily.get("time", [])):
            lines.append(
                f"  {date}：{daily['temperature_2m_min'][i]}~"
                f"{daily['temperature_2m_max'][i]}°C，"
            )
    return "\n".join(lines)

