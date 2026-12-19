@echo off
echo ===================================================
echo SACAS Project Automated Setup
echo ===================================================

echo [1] Deleting old virtual environment...
if exist env rmdir /s /q env

echo [2] Creating new virtual environment...
python -m venv env

echo [3] Activating environment and installing packages...
call env\Scripts\activate.bat
echo Upgrading pip...
python -m pip install --upgrade pip
echo Installing required libraries (this may take a few minutes)...
pip install django mssql-django djangorestframework opencv-python numpy tensorflow Pillow python-dateutil pillow-heif ultralytics

echo [4] Running Database Migrations...
python manage.py makemigrations
python manage.py migrate

echo [5] Creating Superuser (Admin)...
python create_admin.py

echo ===================================================
echo Setup Complete! Starting Server...
echo ===================================================
python manage.py runserver
pause
