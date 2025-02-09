"""
errors.py
自定义错误类
"""


class WeatherError(Exception):
    """天气查询相关错误"""

    pass


class ApiKeyError(WeatherError):
    """API密钥错误"""

    pass


class NetworkError(WeatherError):
    """网络错误"""

    pass


class ApiResponseError(WeatherError):
    """API响应错误"""

    pass


class CityNotFoundError(WeatherError):
    """城市未找到错误"""

    pass
