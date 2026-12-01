# 第 6 课：把你的用例改造成"数据驱动"

上一课你自己写了 2 条查 999 号用户的用例，现在 27 passed。这一课把它升级：**一次测 3 个不存在的 id（999、888、777）**，跑完变成 31 passed。

## 先想明白为什么要改

你现在写的是：

```python
def test_get_user_999_status_404(client):
    resp = client.get_user(999)
    assert resp.status_code == 404
```

如果我还想测 888 和 777，难道要复制粘贴 3 遍？不用。**数据驱动就是：一个函数，喂几组数据，pytest 自动跑几次。**

## 动手改（只改你上一课加的那 2 条）

> 重要：上一课那 2 条你实际写在了 `test_login.py` 里（打开哪个文件就粘到哪个文件），不是在 `test_users.py`。这不影响运行——pytest 会收集所有 `test_` 开头的用例，不管它在哪个文件。所以下面就在 `test_login.py` 里改。

### 第 1 步：确认 import pytest 已有

打开 `test_login.py`，看第一行是不是 `import pytest`。**已经有了**（第 3 课加的），不用再加。

### 第 2 步：找到你上一课写的这 2 条

在 `test_login.py` 文件最末尾，长这样：

```python
def test_get_user_999_status_404(client):
    resp = client.get_user(999)
    assert resp.status_code == 404


def test_get_user_999_body_empty(client):
    resp = client.get_user(999)
    assert resp.json() == {}
```

### 第 3 步：把这 2 条整体删掉，换成下面这段

```python
@pytest.mark.parametrize("user_id", [999, 888, 777])
def test_get_missing_user_status_404(client, user_id):
    resp = client.get_user(user_id)
    assert resp.status_code == 404


@pytest.mark.parametrize("user_id", [999, 888, 777])
def test_get_missing_user_body_empty(client, user_id):
    resp = client.get_user(user_id)
    assert resp.json() == {}
```

**注意：`@pytest.mark.parametrize` 是以 `@` 开头的，紧贴在函数上方，中间不要空行。**

### 第 4 步：保存，重新跑

`Ctrl + S` 保存，双击 `run_tests.bat`。

## 应该看到

```text
31 passed
```

而且终端里能看到带数据的用例名，比如：

```text
test_get_missing_user_status_404[999] PASSED
test_get_missing_user_status_404[888] PASSED
test_get_missing_user_status_404[777] PASSED
```

## 逐行看懂你改了什么

```python
@pytest.mark.parametrize("user_id", [999, 888, 777])
# 翻译：下面这个函数要跑 3 次，每次把列表里的一个数塞给 user_id

def test_get_missing_user_status_404(client, user_id):
    # 参数里多了 user_id，pytest 会把 999、888、777 依次传进来

    resp = client.get_user(user_id)
    # 分别去查 999 号、888 号、777 号

    assert resp.status_code == 404
    # 每次都核对：是不是 404？
```

**原来的 2 条 → 现在的 6 条**（2 个函数 × 3 组数据），所以总数从 27 变成 31。

## 这一步值钱在哪

以后你要测 100 个不存在的 id，不用写 100 个函数，只要在列表里加 100 个数字：

```python
@pytest.mark.parametrize("user_id", [999, 888, 777, 666, 555, ...])
```

这就是简历上那句"掌握数据驱动测试"的由来。

## 如果没看到 31 passed

- 检查第一行的 `import pytest` 有没有加
- 检查 `@pytest.mark.parametrize` 是不是紧贴函数上方、有没有写错单词
- 打开 `reports/report.html` 看红色用例的报错，截图发我

## 完成后

跟我说一声"31 passed 了"。下一步我们把这几天新增的用例**同步到 GitHub**，让你的仓库也从 20 条变成 31 条——那才是简历上真正拿得出手的数字。
