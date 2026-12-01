"""用户模块的接口用例。

命名规则：test_ 开头，pytest 才会收集。
每条用例只验证一个点，失败了容易定位。
"""


def test_get_users_status_200(client):
    resp = client.get_users(page=2)
    assert resp.status_code == 200, f"期望 200，实际 {resp.status_code}"


def test_get_users_data_length(client):
    resp = client.get_users(page=2)
    data = resp.json()["data"]
    assert len(data) == 6, f"第 2 页应有 6 条数据，实际 {len(data)} 条"


def test_get_users_total_pages(client):
    resp = client.get_users(page=2)
    assert resp.json()["total_pages"] == 2


def test_get_users_item_fields_exist(client):
    resp = client.get_users(page=2)
    first = resp.json()["data"][0]
    for field in ("id", "email", "first_name", "last_name", "avatar"):
        assert field in first, f"用户对象缺少字段：{field}"


def test_get_user_by_id_status(client):
    resp = client.get_user(2)
    assert resp.status_code == 200


def test_get_user_email(client):
    resp = client.get_user(2)
    assert resp.json()["data"]["email"] == "george.bluth@reqres.in"


def test_get_missing_user_status_404(client):
    resp = client.get_user(23)
    assert resp.status_code == 404, f"期望 404，实际 {resp.status_code}"


def test_get_missing_user_body_empty(client):
    resp = client.get_user(23)
    assert resp.json() == {}, "不存在的用户应返回空对象"


def test_get_users_invalid_page_returns_400(client):
    resp = client.get_users(page=0)
    assert resp.status_code == 400


def test_get_users_page_999_empty_data(client):
    resp = client.get_users(page=999)
    assert resp.json()["data"] == []


def test_create_user_status_201(client):
    resp = client.create_user(name="morpheus", job="leader")
    assert resp.status_code == 201


def test_create_user_returns_id_and_created_at(client):
    resp = client.create_user(name="morpheus", job="leader")
    body = resp.json()
    assert body["id"] == "123"
    assert "createdAt" in body and body["createdAt"].endswith("Z")


def test_update_user_put_status_200(client):
    resp = client.update_user(2, {"name": "John", "job": "developer"})
    assert resp.status_code == 200


def test_update_user_put_updated_at(client):
    resp = client.update_user(2, {"name": "John", "job": "developer"})
    body = resp.json()
    assert "updatedAt" in body and body["updatedAt"].endswith("Z")
    assert body["job"] == "developer"


def test_update_user_patch_status_200(client):
    resp = client.update_user(2, {"job": "zion resident"}, partial=True)
    assert resp.status_code == 200
    assert resp.json()["job"] == "zion resident"


def test_delete_user_status_204(client):
    resp = client.delete_user(2)
    assert resp.status_code == 204
