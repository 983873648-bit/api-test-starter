# 第 3 课：数据驱动（parametrize）

上一课你自己写了 2 条用例，现在是 22 passed。

这一课学一个面试常问的词：**数据驱动**。

大白话：**一个测试函数，喂给它不同的数据，pytest 自动跑多次。**

---

## 第 1 步：在最顶部加一行

打开 `test_login.py`，在文件**第一行**加上：

```python
import pytest
```

> 注意：是加在最上面，原来那些 `def test_...` 不要动。

---

## 第 2 步：在文件末尾粘贴这段代码

把光标移到文件最末尾，按两下回车，粘贴：

```python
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
```

按 `Ctrl + S` 保存。

---

## 第 3 步：看懂它

| 代码 | 大白话 |
|---|---|
| `import pytest` | 把 pytest 工具箱拿进来，才能用 `@pytest.mark.parametrize` |
| `@pytest.mark.parametrize(...)` | 告诉 pytest：下面这个函数要用多组数据跑多次 |
| `"email, password, expected_error"` | 三个变量的名字 |
| `[ (...), (...), (...) ]` | 三组数据，每一行跑一次 |
| `def test_login_invalid_credentials(...)` | 测试函数，参数名要和上面写的变量名一致 |
| `assert ... == expected_error` | 每次用当前这组数据去检查 |

**一个函数 → 3 组数据 → pytest 自动生成 3 条用例。**

这就是数据驱动：测试逻辑只写一遍，数据单独列出来。

---

## 第 4 步：运行

双击 `run_tests.bat`。

这次应该看到：

```text
25 passed
```

比上一课多了 3 条，就是刚才那 3 组数据生成的。

报告里会出现三条名字里带 `invalid_credentials` 的用例，后面带着不同的数据。

---

## 为什么这东西有用

以后你要测 100 种登录失败情况，不用写 100 个函数，只要在列表里加 100 行数据。

简历上写“掌握数据驱动测试”，说的就是这个。

---

## 做完这一步，你已经会了

- 跑项目、看报告
- 故意改坏、读懂失败
- 自己写新用例
- **数据驱动（parametrize）**

下一课：我们做一件“像真实工作”的事——把配置从代码里挪到 `.env` 文件，学习敏感信息不写死在代码里。
