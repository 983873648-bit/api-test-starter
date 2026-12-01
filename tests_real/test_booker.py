"""真实公开接口 Restful Booker 的测试用例。

重要：真实接口不按教科书来，所以断言全部按实测结果写——
  创建成功返回 200（教科书说 201）
  删除成功返回 201（教科书说 204）
  密码错误返回 200 + {"reason": "Bad credentials"}（教科书说 401）
这正是真实项目里测试工程师的价值：把实际行为记录下来、盯住它别乱变。
"""

import pytest

from real_api_client import sample_booking


# ---------- 查（GET）----------

def test_ping(client):
    resp = client.ping()
    assert resp.status_code == 201


def test_get_booking_status_200(client):
    resp = client.get_booking(1)
    assert resp.status_code == 200


def test_get_booking_fields(client):
    resp = client.get_booking(1)
    body = resp.json()
    for key in ("firstname", "lastname", "totalprice", "depositpaid", "bookingdates"):
        assert key in body


@pytest.mark.parametrize("booking_id", [999999, 999998, 999997])
def test_missing_booking_404(client, booking_id):
    resp = client.get_booking(booking_id)
    assert resp.status_code == 404


def test_query_by_firstname(client):
    resp = client.query_bookings(firstname="Jim")
    assert resp.status_code == 200
    ids = [item["bookingid"] for item in resp.json()]
    assert len(ids) > 0


# ---------- 登录鉴权 ----------

def test_auth_success_has_token(client):
    resp = client.auth()
    assert resp.status_code == 200
    assert len(resp.json()["token"]) > 0


def test_auth_wrong_password_reason(client):
    resp = client.auth(password="wrongpass")
    assert resp.status_code == 200
    assert resp.json()["reason"] == "Bad credentials"


def test_update_without_token_403(client):
    resp = client.update_booking(1, sample_booking())
    assert resp.status_code == 403


# ---------- 增改删 ----------

def test_create_booking_status_200(client, token):
    resp = client.create_booking()
    assert resp.status_code == 200
    booking_id = resp.json()["bookingid"]
    assert booking_id > 0
    client.delete_booking(booking_id, token)


@pytest.mark.parametrize("firstname", ["Alice", "Bob", "Carol"])
def test_create_booking_data_driven(client, token, firstname):
    resp = client.create_booking(sample_booking(firstname=firstname))
    assert resp.status_code == 200
    assert resp.json()["booking"]["firstname"] == firstname
    client.delete_booking(resp.json()["bookingid"], token)


def test_update_booking_with_token(client, token, booking):
    booking_id, _ = booking
    resp = client.update_booking(
        booking_id, sample_booking(firstname="UpdatedByTest"), token=token
    )
    assert resp.status_code == 200
    assert resp.json()["firstname"] == "UpdatedByTest"


def test_delete_booking_status_201(client, token, booking):
    booking_id, _ = booking
    resp = client.delete_booking(booking_id, token=token)
    assert resp.status_code == 201
