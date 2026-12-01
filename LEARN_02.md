# 第 2 课：自己写一条新用例

上一课你已经会了：跑项目、看报告、故意改坏、读懂失败。

这一课的目标：**你自己新增 2 条用例，把 20 passed 变成 22 passed。**

新增的场景是：**密码输错时，服务器应该拒绝登录，返回 400。**

---

## 第 1 步：打开文件

进入 `tests` 文件夹，用记事本打开 `test_login.py`。

**把光标移到文件最末尾**，按两下回车，空出两行。

> 注意：是贴到文件最后，不要覆盖原来的内容。

---

## 第 2 步：把这两段代码贴到最下面

```python
def test_login_wrong_password_status_400(client):
    resp = client.login(email="eve.holt@reqres.in", password="wrongpass")
    assert resp.status_code == 400


def test_login_wrong_password_error_message(client):
    resp = client.login(email="eve.holt@reqres.in", password="wrongpass")
    assert resp.json()["error"] == "Invalid credentials"
```

按 `Ctrl + S` 保存。

---

## 第 3 步：逐行看懂你刚写的东西

| 代码 | 大白话 |
|---|---|
| `def test_login_wrong_password_status_400(client):` | 定义一个新测试，名字叫“密码错误时状态码是 400” |
| `client` | 项目自动给你的“发请求助手”，直接用就行 |
| `client.login(...)` | 让助手去登录 |
| `password="wrongpass"` | 故意输错密码（只要不是正确的 `cityslicka` 就行） |
| `assert resp.status_code == 400` | 断言：我期待服务器返回 400，表示拒绝 |
| `resp.json()["error"]` | 从服务器返回的内容里取出 `error` 这个字段 |
| `assert ... == "Invalid credentials"` | 断言：错误信息必须是 `Invalid credentials` |

一条接口用例的套路永远是：

```text
发一个请求  →  拿到返回结果  →  用 assert 检查期待值
```

---

## 第 4 步：运行

回到项目文件夹，双击 `run_tests.bat`。

这次你应该看到：

```text
22 passed
```

打开报告，会看到最上面多了两条绿色用例：

- `test_login_wrong_password_status_400`
- `test_login_wrong_password_error_message`

---

## 如果失败了

不要慌，看报告里的三样东西：

1. `assert 实际值 == 期待值` —— 哪个数字/文字对不上
2. `where ... = <Response [...]>.xxx` —— 实际值从哪来
3. `test_login.py:行号` —— 出错在第几行

改完再跑一次就行。

---

## 做完这一步，你已经会了

- 跑项目、看报告
- 故意改坏、读懂失败
- **自己写新用例**

下一课：用 `pytest.mark.parametrize` 把多条相似用例合并成一条，学习“数据驱动”。
