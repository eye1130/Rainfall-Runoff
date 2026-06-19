@echo off
chcp 65001 >nul
echo ========================================
echo   入库流量简易计算 - 一键安装启动脚本
echo ========================================
echo.

echo [1/2] 安装 Python 依赖...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo 依赖安装失败，请确认已安装 Python 3.10+
    pause
    exit /b 1
)
echo.

echo [2/2] 启动服务...
echo 启动后请在浏览器访问：http://localhost:5000
echo 局域网其他电脑请访问：http://%COMPUTERNAME%:5000
echo.
python run.py
pause
