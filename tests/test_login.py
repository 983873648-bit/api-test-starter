import pytest


"""登录模块的接口用例。

登录是最常见的接口场景：成功拿 token，失败拿明确错误。
真实项目里 token 还要带到后续请求的 header 中，这里先练第一步。
"""


def test_login_success_status_200(client):
    resp = client.login(email="eve.holt@reqres.in", password="cityslicka")
    assert resp.status_code == 200


def test_login_success_returns_token(client):
    resp = client.login(email="eve.holt@reqres.in", password="cityslicka")
    token = resp.json().get("token")
    assert token, "登录成功应返回非空 token"


def test_login_missing_password_status_400(client):
    resp = client.login(email="eve.holt@reqres.in")
    assert resp.status_code == 400


def test_login_missing_password_error_message(client):
    resp = client.login(email="eve.holt@reqres.in")
    assert resp.json()["error"] == "Missing password"


def test_login_wrong_password_status_400(client):
    resp = client.login(email="eve.holt@reqres.in", password="wrongpass")
    assert resp.status_code == 400


def test_login_wrong_password_error_message(client):
    resp = client.login(email="eve.holt@reqres.in", password="wrongpass")
    assert resp.json()["error"] == "Invalid credentials"

@pytest.mark.parametrize(
    "email, password, expected_error",
    [
        ("eve.holt@reqres.in", "wrongpass", "Invalid credentials"),
        ("nobody@reqres.in", "cityslicka", "Invalid credentials"),
        ("", "cityslicka", "Missing email or username"),
    ],
)
def test_login_invalid_credentials(client, email, password, expected_error):
    resp = client.login(email=email, password=password)
    assert resp.status_code == 400
    assert resp.json()["error"] == expected_error

@pytest.mark.parametrize("user_id", [999, 888, 777])
def test_get_missing_user_status_404(client, user_id):
    resp = client.get_user(user_id)
    assert resp.status_code == 404


@pytest.mark.parametrize("user_id", [999, 888, 777])
def test_get_missing_user_body_empty(client, user_id):
    resp = client.get_user(user_id)
    assert resp.json() == {}




