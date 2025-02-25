"""
数据模型模块

定义天气数据的标准数据结构。
"""

from dataclasses import dataclass, field


@dataclass
class CurrentWeather:
    """实时天气数据模型"""

    city: str
    country: str
    temp: float
    feels_like: float
    humidity: int
    wind_speed: float
    description: str


@dataclass
class DailyForecast:
    """单日预报数据模型"""

    date: str
    temp_min: float
    temp_max: float
    description: str


@dataclass
class ForecastResult:
    """预报结果，包含多天数据"""

    city: str
    days: list[DailyForecast] = field(default_factory=list)
