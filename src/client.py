"""
api请求模块

封装 OpenWeatherMap HTTP 请求，统一处理网络与响应错误。
"""

import requests

from src import config
from src.errors import ApiResponseError, CityNotFoundError, NetworkError


class WeatherClient:
    """OpenWeatherMap API 客户端"""

    def __init__(self, lang: str = "zh_cn"):
        self.apiKey = config.getApiKey()
        self.lang = lang

    def _get(self, url: str, city: str) -> dict:
        """
        发送 GET 请求并统一处理错误（内部使用）

        Args:
            url (str): 请求地址
            city (str): 城市名称

        Returns:
            dict: 响应 JSON 数据
        """
        params = {
            "q": city,
            "appid": self.apiKey,
            "units": "metric",
            "lang": self.lang,
        }
        try:
            response = requests.get(url, params=params, timeout=config.REQUEST_TIMEOUT)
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

    def fetchCurrentWeather(self, city: str) -> dict:
        """获取城市实时天气"""
        return self._get(config.BASE_URL_CURRENT, city)

    def fetchForecast(self, city: str) -> dict:
        """获取城市未来天气预报（5天/3小时间隔）"""
        return self._get(config.BASE_URL_FORECAST, city)
