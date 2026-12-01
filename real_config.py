"""真实 API 的配置。和原来的 Mock 版本完全分开，互不影响。"""

import os
import socket

# 被测系统：互联网上的公开测试接口（不是我们本机假商店了）
BASE_URL = "https://restful-booker.herokuapp.com"

# 这个公开靶场提供的测试账号，是公开的练习账号，不是私密信息
USERNAME = "admin"
PASSWORD = "password123"

# 真实接口比本机慢，超时给足时间
TIMEOUT = 30


def _port_open(port: int) -> bool:
    """看看本机某个代理端口是不是开着。"""
    s = socket.socket()
    s.settimeout(0.3)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


def get_proxies():
    """自动找一个能用的本地代理，找不到就直连。

    你不用管这个函数在干嘛。它解决的是：命令行默认走的代理端口可能不通，
    这里自动挑一个能通的，避免"浏览器能开、代码连不上"的老问题。
    换一台电脑也能自动适配；想手动指定，设环境变量 API_PROXY 即可。
    """
    custom = os.getenv("API_PROXY")
    if custom:
        return {"http": custom, "https": custom}
    for port in (7897, 51582):
        if _port_open(port):
            proxy = f"http://127.0.0.1:{port}"
            return {"http": proxy, "https": proxy}
    return None
