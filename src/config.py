"""
config.py
配置读取

从.env文件中读取配置项
"""

import os

from dotenv import load_dotenv

from src.errors import ApiKeyError

# 加载环境变量
load_dotenv()

# OPENWEATHERMAP API密钥
BASE_URL_CURRENT = "https://api.openweathermap.org/data/2.5/weather"
BASE_URL_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"

# 超时设置（秒）
REQUEST_TIMEOUT = 10


def getApiKey() -> str:
    """
    获取API密钥
    Return:
        str: API密钥
    Raises:
        ApiKeyError: 如果API密钥未设置或无效

    """
    apiKey = os.getenv("OPENWEATHERMAP_API_KEY")
    if not apiKey:
        raise ApiKeyError("API密钥未设置，请在环境变量中设置OPENWEATHERMAP_API_KEY")
    return apiKey
