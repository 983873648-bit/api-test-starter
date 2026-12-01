@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo === 1/6 初始化 Git 仓库 ===
git init

echo === 2/6 添加所有文件 ===
git add .

echo === 3/6 提交快照 ===
git commit -m "first commit: python api automation starter"

echo === 4/6 设置主分支 ===
git branch -M main

echo === 5/6 连接远程仓库 ===
git remote remove origin 2>nul
git remote add origin https://github.com/983873648-bit/api-test-starter.git

echo === 6/6 上传到 GitHub ===
git push -u origin main

echo.
echo === 完成！请去 GitHub 仓库页面刷新查看 ===
pause
