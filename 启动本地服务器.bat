@echo off
chcp 65001 >nul
echo ========================================
echo   启动本地HTTP服务器
echo ========================================
echo.
echo 正在启动服务器，请稍候...
echo.
echo 服务器启动后，请访问：
echo http://localhost:8000/产品经理问答模型.html
echo.
echo 按 Ctrl+C 可停止服务器
echo ========================================
echo.

cd /d "%~dp0"
python -m http.server 8000

pause
