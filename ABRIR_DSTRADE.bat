@echo off
chcp 65001 >nul
title DSTRADE Wiki - Servidor Local

echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                     DSTRADE WIKI                              ║
echo  ║              Servidor Local de Conocimiento                   ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

:: Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no encontrado en PATH.
    echo Instala Python desde https://python.org o Microsoft Store.
    echo.
    pause
    exit /b 1
)

:: Verificar script del servidor
set SERVER_SCRIPT=%~dp0_scripts\server.py
if not exist "%SERVER_SCRIPT%" (
    echo [ERROR] No se encuentra _scripts\server.py
    echo.
    pause
    exit /b 1
)

echo [OK] Python detectado
echo [OK] Script del servidor encontrado
echo.
echo Iniciando servidor en http://127.0.0.1:8765 ...
echo La wiki se abrira automaticamente en tu navegador.
echo.
echo Presiona Ctrl+C para detener el servidor.
echo.

cd /d "%~dp0"
python "%SERVER_SCRIPT%"

echo.
echo Servidor detenido.
pause