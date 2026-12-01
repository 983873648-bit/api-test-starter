[![API tests](https://github.com/983873648-bit/api-test-starter/actions/workflows/api-tests.yml/badge.svg)](https://github.com/983873648-bit/api-test-starter/actions/workflows/api-tests.yml)

# Python 接口自动化测试入门项目

一个给零基础同学准备的、可以直接跑起来的接口自动化测试项目。

你不需要注册账号、不需要联网、不需要先学会搭建后端。运行 `pytest`，项目会自动启动一个本地 Mock API，然后执行 31 条用例，并生成 HTML 测试报告。

## 这个项目能帮你学到什么

- 用 `requests` 发送 GET / POST / PUT / PATCH / DELETE 请求
- 用 `pytest` 组织用例、写断言、生成报告
- 把接口地址、超时时间等配置集中管理，不散落在用例里
- 用 API Client 封装请求，用例只关心业务逻辑
- 用 Mock 服务模拟接口，解决“练手时没有稳定接口”的问题
- 用 GitHub Actions 实现 push 后自动跑测试

## 目录结构

```text
api-test-starter/
├── api_client.py          # 统一封装 HTTP 请求，用例不直接写 requests
├── config.py              # 配置：BASE_URL、超时时间
├── conftest.py            # pytest 夹具：自动启动 Mock 服务、提供 client
├── mock_server.py         # 本地 Mock API（ imitate ReqRes 风格接口）
├── tests/
│   ├── test_users.py      # 用户模块 16 条用例
│   └── test_login.py      # 登录模块 4 条用例
├── .github/workflows/
│   └── api-tests.yml      # GitHub Actions 自动跑测试
├── requirements.txt       # 依赖清单
├── pytest.ini             # pytest 配置：默认生成 HTML 报告
├── run_tests.bat          # Windows 一键运行
├── run_tests.sh           # macOS / Linux 一键运行
└── README.md
```

## 快速开始

### 方式一：Windows 双击运行

直接双击 `run_tests.bat`。它会自动创建虚拟环境、安装依赖、运行测试。

### 方式二：命令行运行

```bash
python -m venv .venv
# Windows 激活虚拟环境
.venv\Scripts\activate
# macOS / Linux 激活虚拟环境
source .venv/bin/activate

pip install -r requirements.txt
python -m pytest
```

看到类似下面的输出就说明成功了：

```text
tests/test_login.py ...............                                 [ 48%]
tests/test_users.py ................                                [100%]
======================== 31 passed in 1.23s ========================
```

报告位置：`reports/report.html`，用浏览器打开即可看到每个用例的结果。

> 注意：你不需要手动运行 `mock_server.py`，`conftest.py` 会在 pytest 启动时自动拉起它。

## 切换到真实 API（可选）

本项目默认打本地 Mock 服务。等你熟悉后，可以切换到 ReqRes 官方接口：

```bash
# Windows PowerShell
$env:BASE_URL = "https://reqres.in"
python -m pytest

# macOS / Linux
BASE_URL=https://reqres.in python -m pytest
```

切换后大部分用例仍然通过；如果有少数失败，正好练习“如何判断是测试写错了，还是第三方服务变了”。

## 31 条用例清单

| 编号 | 模块 | 用例 | 验证点 | 状态 |
|---|---|---|---|---|
| 1 | 用户 | 获取第 2 页用户 | 状态码 200 | 已实现 |
| 2 | 用户 | 获取第 2 页用户 | 返回 6 条数据 | 已实现 |
| 3 | 用户 | 获取第 2 页用户 | total_pages = 2 | 已实现 |
| 4 | 用户 | 获取第 2 页用户 | 每条数据字段齐全 | 已实现 |
| 5 | 用户 | 查询 id=2 用户 | 状态码 200 | 已实现 |
| 6 | 用户 | 查询 id=2 用户 | email 正确 | 已实现 |
| 7 | 用户 | 查询 id=23 用户 | 状态码 404 | 已实现 |
| 8 | 用户 | 查询 id=23 用户 | 响应体为空对象 | 已实现 |
| 9 | 用户 | 传入 page=0 | 状态码 400 | 已实现 |
| 10 | 用户 | 查询 page=999 | data 为空数组 | 已实现 |
| 11 | 用户 | 创建用户 | 状态码 201 | 已实现 |
| 12 | 用户 | 创建用户 | 返回 id 和 createdAt | 已实现 |
| 13 | 用户 | PUT 全量更新用户 | 状态码 200 | 已实现 |
| 14 | 用户 | PUT 全量更新用户 | 返回 updatedAt 且字段更新 | 已实现 |
| 15 | 用户 | PATCH 部分更新用户 | 状态码 200 且 job 更新 | 已实现 |
| 16 | 用户 | 删除用户 | 状态码 204 | 已实现 |
| 17 | 登录 | 正确账号密码登录 | 状态码 200 | 已实现 |
| 18 | 登录 | 正确账号密码登录 | 返回非空 token | 已实现 |
| 19 | 登录 | 缺少 password | 状态码 400 | 已实现 |
| 20 | 登录 | 缺少 password | 错误提示为 Missing password | 已实现 |
| 21 | 登录 | 密码错误 | 状态码 400 | 已实现 |
| 22 | 登录 | 密码错误 | 错误提示为 Invalid credentials | 已实现 |
| 23-25 | 登录 | 参数化无效登录（3 组数据） | 400 及对应错误信息 | 数据驱动 |
| 26-28 | 用户 | 参数化查不存在用户 999/888/777 | 状态码 404 | 数据驱动 |
| 29-31 | 用户 | 参数化查不存在用户 999/888/777 | 响应体为空对象 | 数据驱动 |

## 简历上可以怎么写

> **接口自动化测试项目（Python）**｜个人项目
> - 基于 pytest + requests 搭建接口自动化框架，封装统一 API Client，实现请求地址与测试数据分离
> - 设计并实现 31 条接口用例，覆盖用户 CRUD、分页、异常参数、登录鉴权等场景，含参数化数据驱动用例
> - 接入 pytest-html 生成可视化测试报告，通过 GitHub Actions 实现提交自动回归
> - 本地实现 Mock API 服务，保证用例可重复执行，不依赖第三方接口稳定性

## 下一步怎么加难度

按这个顺序做，每一步都能写进简历：

1. 把 `config.py` 改成从 `.env` 文件读取配置，练习敏感信息不入库
2. 用 `pytest.mark.parametrize` 把登录失败用例改成数据驱动
3. 引入 `jsonschema`，校验响应结构而不只是单个字段
4. 把 Mock 服务换成你自己用 FastAPI 写的小服务，模拟真实业务链路
5. 接一个真实公开 API（推荐 Restful Booker，带 token 鉴权）
6. 引入 Allure 报告，在 README 里贴报告截图

先把这 20 条跑通，再谈进阶。零基础阶段最怕的不是写得少，而是项目跑不起来。
