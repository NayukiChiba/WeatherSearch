"""
命令行参数模块

定义并解析命令行参数。
"""

import argparse


def buildParser() -> argparse.ArgumentParser:
    """
    构建命令行参数解析器

    Returns:
        argparse.ArgumentParser: 配置好的解析器
    """
    parser = argparse.ArgumentParser(
        description="天气预报查询工具",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument(
        "--city",
        type=str,
        required=True,
        help="城市名称（英文），例如：Beijing",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=3,
        help="未来预报天数，默认 3 天（最多 5 天）",
    )
    parser.add_argument(
        "--lang",
        type=str,
        default="zh_cn",
        help="天气描述语言，默认 zh_cn（中文）",
    )
    return parser


def parseArgs():
    """
    解析命令行参数

    Returns:
        argparse.Namespace: 解析后的参数对象
    """
    parser = buildParser()
    return parser.parse_args()
