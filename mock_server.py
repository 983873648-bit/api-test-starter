"""一个极简 Mock API 服务。

为什么要有它？
1. 零基础阶段不用注册账号、不用联网，也能练习接口测试
2. 返回结果固定，测试永远不会因为"别人的服务挂了"而失败
3. 你可以把它替换成任何真实 API，用例几乎不用改

运行方式：python mock_server.py
但本项目里你不需要手动运行，pytest 会自动启动它。
"""

import json
import re
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# 12 条固定用户数据，分页时每页 6 条
USERS = [
    {
        "id": i,
        "email": f"user{i}@reqres.in",
        "first_name": f"First{i}",
        "last_name": f"Last{i}",
        "avatar": f"https://reqres.in/img/faces/{i}-image.jpg",
    }
    for i in range(1, 13)
]

# 让 id=2 的数据和 ReqRes 官网示例保持一致，方便对照
USERS[1]["email"] = "george.bluth@reqres.in"
USERS[1]["first_name"] = "George"
USERS[1]["last_name"] = "Bluth"


class MockHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        # 默认日志太吵，这里只在出错时打印
        if args and str(args[1]).startswith(("4", "5")):
            super().log_message(fmt, *args)

    def _send(self, status: int, payload=None):
        body = b"" if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _json_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if not length:
            return {}
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except json.JSONDecodeError:
            return {}

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/health":
            return self._send(200, {"status": "ok"})

        if path == "/api/users":
            params = parse_qs(parsed.query)
            page = int(params.get("page", ["1"])[0])
            if page < 1:
                return self._send(400, {"error": "Invalid page"})
            per_page = 6
            start = (page - 1) * per_page
            data = USERS[start : start + per_page]
            return self._send(
                200,
                {
                    "page": page,
                    "per_page": per_page,
                    "total": len(USERS),
                    "total_pages": 2,
                    "data": data,
                },
            )

        match = re.fullmatch(r"/api/users/(\d+)", path)
        if match:
            user_id = int(match.group(1))
            for user in USERS:
                if user["id"] == user_id:
                    return self._send(200, {"data": user})
            return self._send(404, {})

        return self._send(404, {"error": "Not found"})

    def do_POST(self):
        path = urlparse(self.path).path
        body = self._json_body()

        if path == "/api/login":
            email = body.get("email")
            password = body.get("password")
            if not email:
                return self._send(400, {"error": "Missing email or username"})
            if not password:
                return self._send(400, {"error": "Missing password"})
            if email == "eve.holt@reqres.in" and password == "cityslicka":
                return self._send(200, {"token": "QpwL5tke4Pnpja7X4"})
            return self._send(400, {"error": "Invalid credentials"})

        if path == "/api/users":
            return self._send(
                201,
                {
                    "id": "123",
                    "name": body.get("name"),
                    "job": body.get("job"),
                    "createdAt": _now(),
                },
            )

        return self._send(404, {"error": "Not found"})

    def do_PUT(self):
        return self._handle_update()

    def do_PATCH(self):
        return self._handle_update()

    def _handle_update(self):
        path = urlparse(self.path).path
        match = re.fullmatch(r"/api/users/(\d+)", path)
        if not match:
            return self._send(404, {"error": "Not found"})
        body = self._json_body()
        result = {"updatedAt": _now()}
        result.update(body)
        return self._send(200, result)

    def do_DELETE(self):
        path = urlparse(self.path).path
        match = re.fullmatch(r"/api/users/(\d+)", path)
        if not match:
            return self._send(404, {"error": "Not found"})
        return self._send(204)


def run_server(host: str = "127.0.0.1", port: int = 8000):
    server = ThreadingHTTPServer((host, port), MockHandler)
    server.daemon_threads = True
    server.serve_forever()


if __name__ == "__main__":
    print("Mock API 已启动: http://127.0.0.1:8000")
    print("健康检查: http://127.0.0.1:8000/health")
    run_server()
