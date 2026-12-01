"""集中管理测试配置。

零基础阶段先记住一件事：配置不要散落在用例里。
用例里只写"我要测什么"，"去哪测、超时多少"放在这里。
"""

import os

# 默认打本地 Mock 服务；设置环境变量 BASE_URL 可切换到真实 API
BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000").rstrip("/")

# 单次请求最长等待秒数，防止接口卡死导致测试一直挂起
TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "5"))


def is_local() -> bool:
    """判断当前是否使用本地 Mock 服务。"""
    return BASE_URL.startswith(("http://127.0.0.1", "http://localhost"))
