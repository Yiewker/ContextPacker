@echo off
echo ContextPacker 部署脚本
echo =====================
echo.

echo 检查 Git 状态...
git status --porcelain
if %errorlevel% neq 0 (
    echo Git 仓库状态检查失败
    pause
    exit /b 1
)

echo.
echo 推送代码到 GitHub...
git push origin main
if %errorlevel% neq 0 (
    echo 推送失败，请检查网络连接和 GitHub 仓库设置
    pause
    exit /b 1
)

echo.
echo 推送标签到 GitHub...
git push origin v1.0.0
if %errorlevel% neq 0 (
    echo 标签推送失败
    pause
    exit /b 1
)

echo.
echo ✅ 代码和标签已成功推送到 GitHub!
echo.
echo 接下来请手动完成以下步骤：
echo 1. 访问 https://github.com/yiewker/ContextPacker
echo 2. 点击 "Releases" 然后 "Create a new release"
echo 3. 选择标签 "v1.0.0"
echo 4. 标题设置为: "ContextPacker v1.0.0 - Initial Release"
echo 5. 复制 release_notes.md 的内容到描述框
echo 6. 上传 dist\ContextPacker.exe 文件
echo 7. 点击 "Publish release"
echo.
pause
