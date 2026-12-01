# 第 5 课：你自己造一条"查无此人"的用例

这一课的目标：把你的答案（查 999 号用户应该返回 404）变成一条真正的测试代码，跑出来从 25 passed 变成 27 passed。

## 先记住刚才的结论

查一个不存在的人 → 商店应该回 404，而且内容是空的 `{}`。

## 动手写（只做这几步）

### 第 1 步：打开文件

进入 `tests` 文件夹，右键 `test_users.py` → 打开方式 → 记事本。

### 第 2 步：光标移到文件最末尾

按 `Ctrl + End`（跳到文件最后），再按两下回车，空出两行。

### 第 3 步：把下面这段原样粘贴进去

```python
def test_get_user_999_status_404(client):
    resp = client.get_user(999)
    assert resp.status_code == 404


def test_get_user_999_body_empty(client):
    resp = client.get_user(999)
    assert resp.json() == {}
```

**注意：是粘贴到文件末尾，不要覆盖原来的代码。**

### 第 4 步：保存

按 `Ctrl + S`。

### 第 5 步：重新跑

回到项目文件夹，双击 `run_tests.bat`。

## 应该看到

```text
27 passed
```

比之前多 2 条，就是你自己刚写的这两条。

## 这两条代码在说什么（逐行翻译）

第一条：

```python
def test_get_user_999_status_404(client):   # 给这条用例起名：查999号，应该是404
    resp = client.get_user(999)              # 让服务员去问"999号是谁"
    assert resp.status_code == 404           # 核对：商店是不是回的404？
```

第二条：

```python
def test_get_user_999_body_empty(client):   # 给这条用例起名：查999号，内容是空的
    resp = client.get_user(999)              # 同样去问"999号是谁"
    assert resp.json() == {}                 # 核对：商店回的内容是不是空对象？
```

**为什么要写两条？** 因为一条只查一个点，坏了以后一眼知道是哪里坏了：

- 如果第一条红了 → 状态码不对（商店没回 404）
- 如果第二条红了 → 内容不对（404 时应该给空内容）

## 为什么要分"查人"和"查页"

你的项目里已经有一条 `test_get_users_page_999_empty_data`，它查的是第 999 页，期待 200 + 空列表。而你新写的是查 999 号这个人，期待 404。

```text
GET /api/users/999          → 404（这个人不存在）
GET /api/users?page=999     → 200 + 空列表（翻页动作成功，但这页没人）
```

记住这个区别，面试很爱问。

## 如果没看到 27 passed

- 打开 `reports/report.html`，找红色的用例，点开看报错
- 把红色那条截图发我，我帮你看

## 完成后

跟我说一声"27 passed 了"，下一步我带你做一件更像真工作的事：**把这两条改写成数据驱动，一次测 3 个不存在的 id（999、888、777）**。
