"""pytest 的全局夹具与启动钩子。

这里做了两件对零基础很友好的事：
1. 跑 pytest 时自动启动本地 Mock 服务，不需要你手动开终端
2. 提供 client 夹具，用例函数直接声明参数就能拿到 API 客户端
"""

import threading
import time
import urllib.request

import pytest

from api_client import ReqResClient
from config import BASE_URL, is_local

_server_thread = None


def _wait_ready(url: str, timeout: float = 5) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(f"{url}/health", timeout=0.3) as resp:
                if resp.status == 200:
                    return True
        except Exception:
            time.sleep(0.05)
    return False


def pytest_configure(config):
    global _server_thread
    if not is_local():
        return

    from mock_server import run_server

    _server_thread = threading.Thread(
        target=run_server,
        args=("127.0.0.1", 8000),
        daemon=True,
    )
    _server_thread.start()

    if not _wait_ready(BASE_URL):
        raise RuntimeError(
            "本地 Mock 服务启动失败，请检查 8000 端口是否被占用。"
        )


@pytest.fixture(scope="session")
def client():
    instance = ReqResClient()
    yield instance
    instance.close()
