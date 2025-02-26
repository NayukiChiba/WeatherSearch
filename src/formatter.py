"""
输出格式化模块

将天气模型数据格式化为友好的命令行字符串。
"""

from src.models import CurrentWeather, ForecastResult


def formatCurrentWeather(weather: CurrentWeather) -> str:
    """
    格式化实时天气信息

    Args:
        weather (CurrentWeather): 实时天气模型

    Returns:
        str: 可直接打印的格式化字符串
    """
    lines = [
        f"城市：{weather.city}，{weather.country}",
        f"当前：{weather.temp:.0f}°C，{weather.description}",
        f"体感：{weather.feels_like:.0f}°C，湿度 {weather.humidity}%，风速 {weather.wind_speed} m/s",
    ]
    return "\n".join(lines)


def formatForecast(forecast: ForecastResult) -> str:
    """
    格式化未来天气预报

    Args:
        forecast (ForecastResult): 预报结果模型

    Returns:
        str: 可直接打印的格式化字符串
    """
    lines = ["", "未来预报："]
    for day in forecast.days:
        lines.append(
            f"  {day.date}：{day.temp_min:.0f}~{day.temp_max:.0f}°C，{day.description}"
        )
    return "\n".join(lines)
