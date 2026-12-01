[![API tests](https://github.com/983873648-bit/api-test-starter/actions/workflows/api-tests.yml/badge.svg)](https://github.com/983873648-bit/api-test-starter/actions/workflows/api-tests.yml)

# Python 接口自动化测试入门项目

一个给零基础同学准备的、可以直接跑起来的接口自动化测试项目。**包含两套可独立运行的用例**：

- **Mock 环境**（`run_tests.bat`）：本机假商店，31 条用例，0.3 秒跑完，不用联网
- **真实 API 环境**（`run_real_tests.bat`）：互联网公开接口 Restful Booker，16 条用例，约 1 分钟，带 token 鉴权

你不需要注册账号、不需要先学会搭建后端，两套都能一键运行并生成 HTML 报告。

## 这个项目能帮你学到什么

- 用 `requests` 发送 GET / POST / PUT / PATCH / DELETE 请求
- 用 `pytest` 组织用例、写断言、生成报告
- 把接口地址、超时时间等配置集中管理，不散落在用例里
- 用 API Client 封装请求，用例只关心业务逻辑
- 用 Mock 服务模拟接口，解决“练手时没有稳定接口”的问题
- **切换到真实公开 API，处理 token 鉴权、非标准状态码、慢网络**
- 用 parametrize 实现数据驱动，用 fixture 自动创建/清理测试数据
- 用 GitHub Actions 实现 push 后自动跑测试

## 目录结构

```text
api-test-starter/
├── api_client.py          # 统一封装 HTTP 请求，用例不直接写 requests
├── config.py              # 配置：BASE_URL、超时时间
├── conftest.py            # pytest 夹具：自动启动 Mock 服务、提供 client
├── mock_server.py         # 本地 Mock API（ imitate ReqRes 风格接口）
├── tests/
│   ├── test_users.py      # 用户模块 16 条用例（Mock）
│   └── test_login.py      # 登录/数据驱动 15 条用例（Mock）
├── real_config.py         # 真实 API 配置：地址、账号、代理自动探测
├── real_api_client.py     # 真实 API 客户端（含 token 封装）
├── tests_real/
│   ├── conftest.py        # 真实用例夹具：造/删临时预订
│   └── test_booker.py     # Restful Booker 16 条真实用例
├── pytest_real.ini        # 真实 API 测试的 pytest 配置
├── run_real_tests.bat     # Windows 一键跑真实 API 测试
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

## 真实 API 测试（重点）

Windows 双击 `run_real_tests.bat`，或命令行：

```bash
python -m pytest -c pytest_real.ini
```

它会访问互联网上的公开接口 **Restful Booker**，执行 16 条用例，报告在 `reports/report_real.html`。

和 Mock 版本相比，这里能学到真实项目的三个关键词：

1. **token 鉴权**：先登录拿 token，改/删数据时带上它；没 token 会被 403 拒绝
2. **非标准状态码**：创建成功返 200、删除成功返 201、密码错误返 200 + reason——断言必须按实测写，不能照搬教科书
3. **测试数据清理**：fixture 自动创建临时预订并在结束时删除，不污染共享环境

> 首次运行约 1 分钟（国外服务器较慢）。如果报 `ProxyError`，打开本机网络代理后重试即可，代码会自动探测可用代理端口。详见 `LEARN_07.md`。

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
> - **同时维护 Mock 与真实公开 API（Restful Booker）两套用例，共 47 条**
> - 覆盖用户/预订 CRUD、查询、鉴权 token、异常参数，运用 parametrize 数据驱动
> - **识别并适配真实接口非标准状态码（创建 200 / 删除 201 / 鉴权失败 200），断言以实测为准**
> - 通过 fixture 自动创建与清理测试数据，避免污染共享环境
> - 接入 pytest-html 生成可视化测试报告，通过 GitHub Actions 实现提交自动回归
> - 本地实现 Mock API 服务，保证用例可重复执行，不依赖第三方接口稳定性

面试高频问题和大白话答案整理在 `INTERVIEW.md`，建议投简历前过一遍。

## 下一步怎么加难度

按这个顺序做，每一步都能写进简历：

1. 把 `config.py` 改成从 `.env` 文件读取配置，练习敏感信息不入库
2. 用 `pytest.mark.parametrize` 把登录失败用例改成数据驱动
3. 引入 `jsonschema`，校验响应结构而不只是单个字段
4. 把 Mock 服务换成你自己用 FastAPI 写的小服务，模拟真实业务链路
5. ~~接一个真实公开 API~~ ✅ 已完成：Restful Booker 16 条用例，含 token 鉴权与非标准状态码适配
6. 引入 Allure 报告，在 README 里贴报告截图

先把两套用例都跑通（31 + 16），再谈进阶。零基础阶段最怕的不是写得少，而是项目跑不起来。
