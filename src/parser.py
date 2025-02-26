"""
数据解析模块

将 API 返回的原始 JSON 标准化为统一的数据结构，
方便 formatter 模块使用。
"""

from datetime import datetime

from src.models import CurrentWeather, DailyForecast, ForecastResult


def parseCurrentWeather(data: dict) -> CurrentWeather:
    """
    解析实时天气数据

    Args:
        data (dict): API 返回的原始 JSON

    Returns:
        CurrentWeather: 标准化后的天气模型
    """
    return CurrentWeather(
        city=data["name"],
        country=data["sys"]["country"],
        temp=data["main"]["temp"],
        feels_like=data["main"]["feels_like"],
        humidity=data["main"]["humidity"],
        wind_speed=data["wind"]["speed"],
        description=data["weather"][0]["description"],
    )


def parseForecast(data: dict, days: int = 3) -> ForecastResult:
    """
    解析未来天气预报数据

    API 返回的是每 3 小时一条记录，这里按天聚合，
    取每天的最低温/最高温/天气描述（以中午12点的记录为准）。

    Args:
        data (dict): API 返回的原始 JSON
        days (int): 需要的预报天数

    Returns:
        ForecastResult: 预报结果模型
    """
    # 按日期分组
    dailyData: dict[str, list] = {}
    for item in data["list"]:
        # 时间戳转日期字符串
        date = datetime.fromtimestamp(item["dt"]).strftime("%Y-%m-%d")
        if date not in dailyData:
            dailyData[date] = []
        dailyData[date].append(item)

    forecastDays = []
    # 只取前 days 天
    for date in sorted(dailyData.keys())[:days]:
        items = dailyData[date]

        # 计算当天最低/最高气温
        tempMin = min(i["main"]["temp_min"] for i in items)
        tempMax = max(i["main"]["temp_max"] for i in items)

        # 优先取中午12点的天气描述，没有就取第一条
        noonItem = next(
            (i for i in items if "12:00:00" in i["dt_txt"]),
            items[0],
        )
        description = noonItem["weather"][0]["description"]

        forecastDays.append(
            DailyForecast(
                date=date,
                temp_min=tempMin,
                temp_max=tempMax,
                description=description,
            )
        )

    return ForecastResult(city=data["city"]["name"], days=forecastDays)
