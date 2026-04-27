@echo off
title ZERNYX Backup Tool
color 0F

echo ============================================================
echo  ZERNYX Backup Tool
echo ============================================================
echo.

python --version
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta agregado al PATH.
    echo.
    pause
    exit /b
)

echo Ejecutando aplicacion...
echo.

python zernyx_backup_tool.py

pause