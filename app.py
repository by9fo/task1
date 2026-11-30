import platform
import sys
import threading
import webbrowser
from datetime import datetime

from flask import Flask, render_template_string

AUTHOR = "Дунаевский Иван, ИС-293"  # впишите свои данные
URL = "http://127.0.0.1:5000"

# HTML лежит прямо в коде, поэтому PyInstaller не потеряет папку templates
PAGE = """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Демо на Flask</title>
  <style>
    body { margin: 0; min-height: 100vh; display: grid; place-items: center;
           background: #e6edf5; color: #17233a;
           font-family: "Segoe UI", system-ui, sans-serif; }
    main { box-sizing: border-box; width: min(92%, 480px); padding: 32px;
           background: #fff; border-top: 8px solid #1f8a55; }
    h1 { margin: 0 0 24px; font-size: 2rem; line-height: 1.2; }
    dt { color: #56647d; }
    dd { margin: 0 0 16px; font-size: 1.2rem; font-weight: 600; }
  </style>
</head>
<body>
  <main>
    <h1>Сервер на Flask работает</h1>
    <dl>
      <dt>Автор</dt><dd>{{ author }}</dd>
      <dt>Время на сервере</dt><dd>{{ now }}</dd>
      <dt>Версия Python</dt><dd>{{ version }}</dd>
      <dt>Способ запуска</dt><dd>{{ mode }}</dd>
    </dl>
  </main>
</body>
</html>"""

app = Flask(__name__)


@app.route("/")
def index():
    # sys.frozen есть только внутри файла, собранного PyInstaller
    frozen = getattr(sys, "frozen", False)
    return render_template_string(
        PAGE,
        author=AUTHOR,
        now=datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
        version=platform.python_version(),
        mode="исполняемый файл (PyInstaller)" if frozen else "скрипт app.py",
    )


if __name__ == "__main__":
    print(f"Страница: {URL}  |  Остановить сервер: Ctrl+C")
    threading.Timer(1.0, webbrowser.open, args=[URL]).start()
    app.run(host="127.0.0.1", port=5000)
