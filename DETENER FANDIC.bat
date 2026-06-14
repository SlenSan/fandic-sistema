@echo off
title Sistema FANDIC - Deteniendo...
color 1F
cls

echo.
echo  =============================================
echo   FANDIC - Deteniendo el sistema
echo  =============================================
echo.

:: Detener el backend Flask
echo  Deteniendo servidor...
taskkill /fi "WINDOWTITLE eq Backend FANDIC*" /f >nul 2>&1

:: Detener MongoDB
echo  Deteniendo base de datos...
taskkill /fi "WINDOWTITLE eq MongoDB FANDIC*" /f >nul 2>&1

:: Por si acaso, también por nombre de proceso
taskkill /im mongod.exe /f >nul 2>&1

color 2F
echo.
echo  =============================================
echo   Sistema detenido. Los datos estan guardados.
echo  =============================================
echo.
timeout /t 3 /nobreak >nul
exit
