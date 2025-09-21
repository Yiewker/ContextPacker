@echo off
echo 正在构建 ContextPacker...
echo.

echo 1. 清理之前的构建文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist ContextPacker.spec del ContextPacker.spec

echo 2. 运行单元测试...
python -m unittest tests.test_logic -v
if %errorlevel% neq 0 (
    echo 测试失败，停止构建
    pause
    exit /b 1
)

echo.
echo 3. 开始打包...
pyinstaller --onefile --windowed --icon=icon.png --name=ContextPacker main.py

if %errorlevel% eq 0 (
    echo.
    echo 构建成功！
    echo 可执行文件位于: dist\ContextPacker.exe
    echo.
    pause
) else (
    echo.
    echo 构建失败！
    pause
    exit /b 1
)
