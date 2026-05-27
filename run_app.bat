@echo off
echo ===================================================
echo   TechBol - Inicializando Base de Datos y Servidor
echo ===================================================
echo.

:: Activar el entorno virtual
call .venv\Scripts\activate

:: Definir la variable de entorno FLASK_APP
set FLASK_APP=run.py

:: Inicializar migraciones si no se han inicializado
if not exist migrations (
    echo [1/3] Inicializando carpeta de migraciones (flask db init)...
    flask db init
) else (
    echo [1/3] Carpeta de migraciones ya existente.
)
echo.

:: Crear la migracion inicial
echo [2/3] Creando migracion inicial (flask db migrate)...
flask db migrate -m "Migracion Inicial"
echo.

:: Aplicar los cambios a la base de datos
echo [3/3] Aplicando cambios a la base de datos (flask db upgrade)...
flask db upgrade
echo.

echo ===================================================
echo   TechBol - Iniciando Servidor de Desarrollo Flask
echo ===================================================
echo.
python run.py

pause
