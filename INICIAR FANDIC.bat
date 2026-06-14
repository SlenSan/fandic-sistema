@echo off
title Sistema FANDIC - Iniciando...
color 1F
cls

echo.
echo =============================================
echo  FANDIC - Sistema de Gestion
echo =============================================
echo.

:: Verificar que MongoDB este instalado como servicio
sc query MongoDB >nul 2>&1
if %errorlevel% neq 0 (
    color 4F
    echo [ERROR] MongoDB no esta instalado.
    pause
    exit /b 1
)

:: Iniciar MongoDB si no esta iniciado
net start MongoDB >nul 2>&1

:: Verificar Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    color 4F
    echo [ERROR] Python no esta instalado.
    pause
    exit /b 1
)

echo Iniciando servidor...

start /min "Backend FANDIC" cmd /c "cd /d "%~dp0backend" && python app.py"

echo Esperando a que el sistema este listo...
timeout /t 5 /nobreak >nul

:ESPERAR
curl -s http://127.0.0.1:5000 >nul 2>&1
if %errorlevel% neq 0 (
    timeout /t 2 /nobreak >nul
    goto ESPERAR
)

echo.
echo Sistema iniciado correctamente.
echo.

start "" "%~dp0frontend\index.html"

timeout /t 3 /nobreak >nul
exit