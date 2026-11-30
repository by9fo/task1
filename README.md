## Что внутри
- `app.py` — сервер на Flask и демо-страница
- `requirements.txt` — список библиотек
- `flask_demo.pdf` — скриншот работающего приложения

## Как запустить из исходников
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Страница откроется по адресу http://127.0.0.1:5000

## Как собрать exe
```
python -m PyInstaller --onefile --name FlaskDemo app.py
```
Готовый файл появится в папке `dist` (`dist\FlaskDemo.exe`).

## Что использовалось
Python 3.13, Flask, PyInstaller, VS Code
