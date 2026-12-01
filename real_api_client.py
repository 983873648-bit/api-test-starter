"""真实 API 客户端：把所有发请求的细节藏在这里，用例只管调用。

对比一下原来的 api_client.py：结构几乎一样，只是 base_url 从本机
http://127.0.0.1:8000 换成了互联网地址，并且多了 token 的封装。
这就是"封装"的好处——换被测系统，用例基本不用改。
"""

import copy

import requests

from real_config import BASE_URL, USERNAME, PASSWORD, TIMEOUT, get_proxies

DEFAULT_BOOKING = {
    "firstname": "WorkBuddy",
    "lastname": "Learner",
    "totalprice": 100,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
    "additionalneeds": "Lunch",
}


def sample_booking(**overrides):
    """造一份预订数据。传 firstname="Tom" 就能把名字换掉。"""
    data = copy.deepcopy(DEFAULT_BOOKING)
    data.update(overrides)
    return data


class RealApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.proxies = get_proxies()
        self.timeout = TIMEOUT
        self._token = None

    def _request(self, method, path, **kwargs):
        """所有请求都从这里发出去：统一地址、超时、代理。"""
        kwargs.setdefault("timeout", self.timeout)
        if self.proxies:
            kwargs["proxies"] = self.proxies
        return requests.request(method, f"{self.base_url}{path}", **kwargs)

    def ping(self):
        return self._request("GET", "/ping")

    def get_booking(self, booking_id):
        return self._request("GET", f"/booking/{booking_id}")

    def query_bookings(self, **params):
        return self._request("GET", "/booking", params=params)

    def auth(self, username=USERNAME, password=PASSWORD):
        return self._request(
            "POST", "/auth", json={"username": username, "password": password}
        )

    def get_token(self):
        """拿 token，拿过一次就记住，不用每条用例都重新登录。"""
        if self._token is None:
            resp = self.auth()
            self._token = resp.json().get("token")
        return self._token

    def create_booking(self, payload=None):
        return self._request("POST", "/booking", json=payload or sample_booking())

    def update_booking(self, booking_id, payload, token=None):
        cookies = {"token": token} if token else None
        return self._request(
            "PUT", f"/booking/{booking_id}", json=payload, cookies=cookies
        )

    def delete_booking(self, booking_id, token=None):
        cookies = {"token": token} if token else None
        return self._request("DELETE", f"/booking/{booking_id}", cookies=cookies)
