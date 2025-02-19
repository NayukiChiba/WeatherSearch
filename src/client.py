"""
client.py
api请求模块
负责像OpenWeatherMap API发送请求并处理响应

"""

import requests

from src import config
from src.errors import ApiResponseError, CityNotFoundError, NetworkError


def fetchCurrentWeather(city: str, lang: str = "zh_cn") -> dict:
    """
    获取当前天气信息
    Args:
        city (str): 城市名称
    Returns:
        dict: 当前天气信息
    Raises:
        requests.RequestException: 请求失败时抛出
    """
    apiKey = config.getApiKey()
    params = {"q": city, "appid": apiKey, "units": "metric", "lang": lang}
    try:
        response = requests.get(
            config.BASE_URL_CURRENT, params=params, timeout=config.REQUEST_TIMEOUT
        )
    except requests.exceptions.ConnectionError:
        raise NetworkError("网络连接错误，请检查您的网络连接")
    except requests.exceptions.Timeout:
        raise NetworkError("请求超时，请稍后再试")

    # 处理API错误响应
    if response.status_code == 401:
        raise ApiResponseError("API Key 无效或已过期")
    if response.status_code != 200:
        raise ApiResponseError(f"API 请求失败，状态码：{response.status_code}")

    return response.json()


def fetchForecast(city: str, lang: str = "zh_cn") -> dict:
    """
    获取城市未来天气预报（5天/3小时间隔）

    Args:
        city (str): 城市名称
        lang (str): 返回语言，默认中文

    Returns:
        dict: API 返回的原始 JSON 数据
    """
    apiKey = config.getApiKey()
    params = {
        "q": city,
        "appid": apiKey,
        "units": "metric",
        "lang": lang,
    }

    try:
        response = requests.get(
            config.BASE_URL_FORECAST,
            params=params,
            timeout=config.REQUEST_TIMEOUT,
        )
    except requests.exceptions.ConnectionError:
        raise NetworkError("网络连接失败，请检查网络")
    except requests.exceptions.Timeout:
        raise NetworkError("请求超时，请稍后重试")

    if response.status_code == 404:
        raise CityNotFoundError(f"城市不存在：{city}")
    if response.status_code == 401:
        raise ApiResponseError("API Key 无效或已过期")
    if response.status_code != 200:
        raise ApiResponseError(f"API 请求失败，状态码：{response.status_code}")

    return response.json()
