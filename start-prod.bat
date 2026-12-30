@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ==========================================
echo   生产模式启动：FastAPI(8000) + Nginx(80)
echo   访问地址: http://www.meituan-demo.com
echo ==========================================
echo.

echo [1/4] 清理 8000 端口上的旧后端进程...
for /f "tokens=5" %%p in ('netstat -ano ^| findstr ":8000" ^| findstr LISTENING') do (
    echo     结束旧进程 PID %%p
    taskkill /PID %%p /F >nul 2>nul
)
echo.

echo [2/4] 启动后端（生产模式，不带 --reload）...
start "后端-生产8000" cmd /k "cd /d %~dp0server && .venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000 --workers 1 --proxy-headers --log-level info"
echo     后端窗口已开，等它打印 Uvicorn running on http://0.0.0.0:8000
echo.

echo [3/4] 检查 Nginx(80)...
netstat -ano | findstr ":80 " | findstr LISTENING >nul 2>nul
if errorlevel 1 (
    echo     Nginx 没在跑，正在启动...
    start "Nginx-80" /D "D:\nginx" "D:\nginx\nginx.exe"
) else (
    echo     Nginx 已在运行，跳过（改了 conf 请执行 nginx -s reload）
)
echo.

echo [4/4] 检查前端产物 dist...
if exist "%~dp0dist\index.html" (
    echo     dist 存在，Nginx 直接托管
) else (
    echo     [警告] 没有 dist，请先在项目根目录执行 npm run build
)
echo.

echo 页面: http://www.meituan-demo.com
echo 文档: http://127.0.0.1:8000/docs
echo.
echo 停止服务: 关掉后端和 Nginx 窗口，或执行 X:\nginx\nginx.exe -s stop
echo.
pause
