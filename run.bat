@echo off
python -m venv venv
call venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --name FlaskDemo app.py
pause