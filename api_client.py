"""被测接口的统一封装。

用例里不要直接写 requests.get(...)，而是调用这里的方法。
好处：接口地址改了、要加统一请求头了，只改这一个文件。
"""

import requests

from config import BASE_URL, TIMEOUT


class ReqResClient:
    def __init__(self, base_url: str = BASE_URL, timeout: float = TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "api-test-starter/1.0",
            }
        )

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def _request(self, method: str, path: str, **kwargs):
        return self.session.request(
            method,
            self._url(path),
            timeout=self.timeout,
            **kwargs,
        )

    def get_users(self, page: int = 1):
        return self._request("GET", "/api/users", params={"page": page})

    def get_user(self, user_id: int):
        return self._request("GET", f"/api/users/{user_id}")

    def login(self, email: str | None = None, password: str | None = None):
        payload = {}
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        return self._request("POST", "/api/login", json=payload)

    def create_user(self, name: str, job: str):
        return self._request("POST", "/api/users", json={"name": name, "job": job})

    def update_user(self, user_id: int, payload: dict, partial: bool = False):
        method = "PATCH" if partial else "PUT"
        return self._request(method, f"/api/users/{user_id}", json=payload)

    def delete_user(self, user_id: int):
        return self._request("DELETE", f"/api/users/{user_id}")

    def close(self):
        self.session.close()
