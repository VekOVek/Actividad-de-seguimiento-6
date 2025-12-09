@echo off
TITLE Agenda de Contactos
cls
echo.
echo ========================================
echo      APP DE CONTACTOS
echo     Ejercicio 9.1 - POO
echo ========================================
echo.

REM [1/3] Verificando Python...
echo [1/3] Verificando Python...
REM Detecta silenciosamente si usar py o python
where py >nul 2>&1
if %errorlevel% equ 0 (
    set PYTHON_CMD=py
) else (
    set PYTHON_CMD=python
)
echo     Python detectado correctamente.
echo.

REM [2/3] Configurando entorno...
echo [2/3] Configurando entorno...
if not exist "venv" (
    echo     Creando entorno virtual...
    %PYTHON_CMD% -m venv venv >nul 2>&1
    echo     Entorno virtual creado.
) else (
    echo     Entorno virtual ya existe.
)
echo.

REM [3/3] Instalando dependencias...
echo [3/3] Instalando dependencias...
echo     Instalando librerias (esto puede tardar unos segundos)...
call venv\Scripts\activate >nul 2>&1
pip install -r requirements.txt >nul 2>&1
echo     Dependencias instaladas correctamente.
echo.

REM Ejecuta el programa
echo ========================================
echo     Iniciando aplicacion...
echo ========================================
echo.
python main.py
