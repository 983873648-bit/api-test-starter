# 第 4 课：把项目传到 GitHub

目标：让简历里能贴一个链接，HR 点进去就能看到你的代码、用例和自动测试徽章。

你的电脑已经装好 Git 了（版本 2.53.0），所以不用再装。

---

## 准备工作：注册 GitHub

如果你还没有 GitHub 账号：

1. 打开 `https://github.com`
2. 点右上角 **Sign up**
3. 用邮箱注册，验证邮箱

已经有账号就直接登录。

---

## 第 1 步：在 GitHub 网页创建一个仓库

1. 打开 `https://github.com`，登录
2. **最快的方法**：在浏览器地址栏输入 `https://github.com/new` 回车；或者点页面顶部搜索框右边的 **+ ▾** → **New repository**
3. **Repository name** 填：`api-test-starter`
4. Description 可以填：`Python API automation testing starter`
5. 选 **Public**（公开，HR 才能看到）
6. **不要勾选 "Add a README file"**（因为我们本地已经有 README 了）
7. 点 **Create repository**
8. 页面上会出现一段仓库地址，形如：

```text
https://github.com/你的用户名/api-test-starter.git
```

**把这条地址复制下来，后面要用。**

你的用户名是 `983873648-bit`，所以地址应该是：

```text
https://github.com/983873648-bit/api-test-starter.git
```

---

## 第 2 步：在项目文件夹打开命令行

进入项目文件夹：

```text
D:\workbuddy\2026-12-01-14-39-03\api-test-starter
```

在文件夹空白处右键 → **在终端中打开**（或 Git Bash Here）。

> 如果右键没有这个选项：点地址栏，输入 `cmd` 后回车。

---

## 第 3 步：上传

**最简单的方法：直接双击 `upload_to_github.bat`**，它会自动按顺序执行下面 6 条命令。

如果你想手动理解每一条在干嘛，再在命令行里一条一条输入（每输完一条按一次回车）：

```bash
git init
```

```bash
git add .
```

```bash
git commit -m "first commit: python api automation starter"
```

```bash
git branch -M main
```

```bash
git remote add origin https://github.com/你的用户名/api-test-starter.git
```

```bash
git push -u origin main
```

> 第 5 条里的地址，换成你刚才复制的自己的地址。

---

## 这些命令在干嘛

| 命令 | 大白话 |
|---|---|
| `git init` | 把这个文件夹变成 Git 仓库 |
| `git add .` | 把所有文件放进“待提交区” |
| `git commit -m "..."` | 拍一张快照，并写上说明 |
| `git branch -M main` | 把主分支命名为 main |
| `git remote add origin ...` | 告诉 Git 远程仓库在哪 |
| `git push -u origin main` | 把快照上传到 GitHub |

---

## 第 4 步：登录授权

执行 `git push` 时，可能弹出一个 GitHub 登录窗口。

用浏览器登录你的 GitHub 账号，授权即可。

---

## 第 5 步：验证

刷新你的 GitHub 仓库页面，能看到这些文件就成功了：

- `README.md`
- `LEARN.md`、`LEARN_02.md`、`LEARN_03.md`
- `tests` 文件夹
- `.github` 文件夹
- `api_client.py`、`config.py` 等

> `reports` 和 `.venv` 没有上传是正常的，`.gitignore` 已经排除了它们。

---

## 第 6 步：加上自动测试徽章（加分项）

打开 `README.md`，在**第一行**加上：

```markdown
[![API tests](https://github.com/你的用户名/api-test-starter/actions/workflows/api-tests.yml/badge.svg)](https://github.com/你的用户名/api-test-starter/actions/workflows/api-tests.yml)
```

把里面的 `你的用户名` 换成真实的。

保存后，在命令行再执行：

```bash
git add .
git commit -m "docs: add CI badge"
git push
```

刷新 GitHub 仓库页面，看到绿色的 `API tests` 徽章就完成了。

因为 `.github/workflows/api-tests.yml` 已经配好，你以后每次 push，GitHub 都会自动跑一遍 25 条用例。

---

## 常见问题

- **提示 `'git' 不是内部或外部命令`**：说明 Git 没装好，重新安装 Git 并重启命令行
- **push 时要求登录**：按弹窗提示用浏览器登录
- **README 里的徽章显示红色或空白**：等几分钟，GitHub Actions 跑完就变绿
- **想改仓库名**：GitHub 仓库 Settings 里可以改，但本地 `git remote` 也要跟着改

---

## 做完这一步，你的简历可以写

> **接口自动化测试项目（Python）**｜GitHub: github.com/你的用户名/api-test-starter
> - 基于 pytest + requests 搭建接口自动化框架，封装统一 API Client
> - 设计 25 条用例，覆盖 CRUD、鉴权、异常参数，使用 parametrize 实现数据驱动
> - 接入 pytest-html 报告与 GitHub Actions，实现提交自动回归

这一步做完，你就真的有一个能拿去面试的项目了。
