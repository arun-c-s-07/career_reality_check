@echo off
echo ========================================
echo Career Reality Check - Starting Server
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)
echo.

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Running migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Failed to run migrations
    pause
    exit /b 1
)
echo.

echo ========================================
echo Starting Django development server...
echo Open your browser to: http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python manage.py runserver
