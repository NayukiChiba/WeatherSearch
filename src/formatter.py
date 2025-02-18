"""
输出格式化模块

将标准化后的天气数据格式化为友好的命令行字符串。
"""

from typing import Any


def formatCurrentWeather(weather: dict[str, Any]) -> str:
    """
    格式化实时天气信息

    Args:
        weather (dict): parseCurrentWeather 返回的标准数据

    Returns:
        str: 可直接打印的格式化字符串
    """
    lines = [
        f"城市：{weather['city']}，{weather['country']}",
        f"当前：{weather['temp']:.0f}°C，{weather['description']}",
        f"体感：{weather['feels_like']:.0f}°C，"
        f"湿度 {weather['humidity']}%，"
        f"风速 {weather['wind_speed']} m/s",
    ]
    return "\n".join(lines)


def formatForecast(forecastList: list[dict[str, Any]]) -> str:
    """
    格式化未来天气预报

    Args:
        forecastList (list): parseForecast 返回的标准数据列表

    Returns:
        str: 可直接打印的格式化字符串
    """
    lines = ["", "未来预报："]
    for day in forecastList:
        lines.append(
            f"  {day['date']}：{day['temp_min']:.0f}~{day['temp_max']:.0f}°C，{day['description']}"
        )
    return "\n".join(lines)
