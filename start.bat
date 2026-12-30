@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ==========================================
echo   一键启动：后端(8000) + 前端(8080)
echo ==========================================
echo.

echo [1/3] 清理 8000 端口上的旧后端进程...
for /f "tokens=5" %%p in ('netstat -ano ^| findstr ":8000" ^| findstr LISTENING') do (
    echo     结束旧进程 PID %%p
    taskkill /PID %%p /F >nul 2>nul
)
echo.

echo [2/3] 启动后端...
start "后端-8000" cmd /k "cd server && .venv\Scripts\python.exe -m uvicorn main:app --reload"
echo     后端窗口已开，等它打印 Uvicorn running on http://127.0.0.1:8000
echo.

echo [3/3] 检查前端(8080)...
netstat -ano | findstr ":8080" | findstr LISTENING >nul 2>nul
if errorlevel 1 (
    echo     前端没在跑，正在启动...
    start "前端-8080" cmd /k "npm.cmd run serve"
    echo     前端窗口已开，等它打印 Compiled successfully
) else (
    echo     前端已在运行，跳过（它自己会热更新，不用重启）
)
echo.

echo 接口文档: http://127.0.0.1:8000/docs
echo 前端页面: http://127.0.0.1:8080
echo.
pause
