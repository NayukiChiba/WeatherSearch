"""
程序主入口

串联整体流程：解析参数 → 请求 API → 解析数据 → 格式化输出。
"""

import sys

from src.cli import parseArgs
from src.client import WeatherClient
from src.errors import WeatherError
from src.formatter import formatCurrentWeather, formatForecast
from src.parser import parseCurrentWeather, parseForecast


def main():
    """主函数"""
    args = parseArgs()
    client = WeatherClient(lang=args.lang)

    try:
        # 获取并打印实时天气
        rawCurrent = client.fetchCurrentWeather(args.city)
        currentWeather = parseCurrentWeather(rawCurrent)
        print(formatCurrentWeather(currentWeather))

        # 获取并打印未来预报
        rawForecast = client.fetchForecast(args.city)
        forecastResult = parseForecast(rawForecast, args.days)
        print(formatForecast(forecastResult))

    except WeatherError as e:
        print(f"❌ 错误：{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
