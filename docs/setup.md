# Подготовка среды — с наставником, до первого занятия

[На главную](../README.md) · [Проверка проблем](troubleshooting.md)

Эта инструкция для своего учебного компьютера. В корпоративном JupyterHub используй выданное окружение и согласованный командой способ установки. Для старта можно читать уроки без установки, но запуск ячеек требует Python.

## Что устанавливаем

Python 3.11 или 3.12, Git, VS Code с расширениями Microsoft Python и Jupyter. Для Spark дополнительно нужна Java 17 и профиль Spark. В репозитории есть отдельные наборы библиотек:

- `requirements.txt` / `requirements-base.txt`: первые шаги, pandas, Jupyter и Excel; SQL работает через встроенный SQLite.
- `requirements-spark.txt`: базовый набор и PySpark 3.5.7.
- `requirements-forecast.txt`: базовый набор, графики и statsmodels.
- `requirements-all.txt`: весь курс и средства проверки.

Это учебный совместимый набор. Он не должен автоматически заменять версии компании. Точный проверенный набор указан в requirements-tested.txt и VALIDATION.md после проверки материалов.

requirements-tested.txt — снимок именно проверочной Windows-среды; в нём встречаются платформенные пакеты. Для установки используй перечисленные выше профили, а не этот снимок напрямую на другой системе.

## Windows: один раз

1. Скачай Python с [python.org](https://www.python.org/downloads/), Git с [git-scm.com](https://git-scm.com/downloads), VS Code с [code.visualstudio.com](https://code.visualstudio.com/).
2. Полностью распакуй курс. Открой его папку в VS Code: внутри видны README.md, data и notebooks. Вложенная папка с тем же именем после распаковки — частая причина неверного пути.
3. Открой терминал PowerShell в VS Code. Команды ниже выполняются в терминале, не в Python-ячейке. Вводи их по одной, проверяя результат.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-base.txt
.\.venv\Scripts\python.exe -m ipykernel install --prefix .venv --name retail-course --display-name "Python (retail-course)"
.\.venv\Scripts\python.exe scripts/check_environment.py
.\.venv\Scripts\python.exe -m jupyterlab
```

Если установлен Python 3.12, первая команда — `py -3.12 -m venv .venv`; остальные не меняются. Мы не активируем окружение отдельной командой: используем точный путь к его Python, поэтому не нужно менять политику выполнения PowerShell.

Для полного курса вместо requirements-base.txt устанавливай requirements-all.txt. Для одного дополнения достаточно соответствующего файла. Загрузка PySpark большая; сделай это до урока. Сам Python и Java в Git не хранятся.

## Что должно получиться

JupyterLab откроется в браузере или покажет локальный адрес. Не публикуй адрес с token: это доступ к локальной сессии. В Jupyter открой `notebooks/01-first-notebook.ipynb`, выбери ядро Python (retail-course) и выполни служебную ячейку, затем `print(2 + 2)`. Ожидается 4.

В VS Code открой Command Palette → Python: Select Interpreter → `.venv`. При открытии ipynb выбери ядро отдельно справа сверху. Названия пунктов могут немного различаться в зависимости от версии и языка интерфейса.

## Следующие запуски

Из папки курса запускай `.\.venv\Scripts\python.exe -m jupyterlab` либо дважды нажми START_JUPYTER.cmd. Для остановки сохрани ноутбуки, вернись в терминал сервера, нажми Ctrl+C и подтверди остановку, если спросят. Сервер не нужно запускать по одному на каждый ноутбук.

## macOS / Linux

Используй Python 3.11/3.12 и команды `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements-base.txt`, `.venv/bin/python -m ipykernel install --prefix .venv --name retail-course --display-name "Python (retail-course)"`, `.venv/bin/python -m jupyterlab`. Java 17 для Spark настраивается по инструкции своего дистрибутива.

## Контроль наставника

- Открывается ноутбук и выполняется `2 + 2`.
- Загружается sales_tiny.csv, видны восемь строк.
- Можно сохранить CSV и прочитать его обратно.
- Для дня 2 выполняется настоящий Spark-запрос по [инструкции](setup-spark.md).
- Git показывает status, а VS Code открывает diff.
- Вход GitHub и право отправить учебную ветку проверены заранее.

Сначала подтвердите подготовку, затем начинайте отсчёт учебных часов.
