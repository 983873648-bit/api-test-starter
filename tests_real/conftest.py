"""真实 API 用例的夹具（fixture）。"""

import pytest

from real_api_client import RealApiClient, sample_booking


@pytest.fixture(scope="session")
def client():
    """整个测试过程共用一个客户端，token 也只拿一次。"""
    return RealApiClient()


@pytest.fixture(scope="session")
def token(client):
    return client.get_token()


@pytest.fixture
def booking(client, token):
    """需要改/删的用例，先造一间临时客房，用完自动删掉。

    这是个公开共享的测试网站，用完清理是基本礼貌，也保证用例能重复跑。
    """
    payload = sample_booking()
    resp = client.create_booking(payload)
    booking_id = resp.json()["bookingid"]
    yield booking_id, payload
    try:
        client.delete_booking(booking_id, token)
    except Exception:
        pass
