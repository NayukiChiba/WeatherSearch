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