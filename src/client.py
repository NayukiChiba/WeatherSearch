"""
client.py
api请求模块
负责像OpenWeatherMap API发送请求并处理响应

"""
import requests
from src import config

def fetchCurrentWeather(city:str)->dict:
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
    params = {
        "q": city,
        "appid": apiKey,
        "units": "metric",
        "lang": "zh_cn"
    }

    try:
        response = requests.get(
           config.BASE_URL_CURRENT,
            params=params,
            timeout=config.REQUEST_TIMEOUT 
        )
    except requests.exceptions.ConnectionError:
        raise config.NetworkError("网络连接错误，请检查您的网络连接")
    except requests.exceptions.Timeout:
        raise config.NetworkError("请求超时，请稍后再试")
    
    # 处理API错误响应
    if response.status_code == 401:
        raise config.ApiKeyError("API密钥无效，请检查您的API密钥")
    if response.status_code == 401:
        raise config.ApiResponseError("API Key 无效或已过期")
    if response.status_code != 200:
        raise config.ApiResponseError(f"API 请求失败，状态码：{response.status_code}")
    
    return response.json()