# Официальные источники и границы курса

[На главную](../README.md)

Проверено при подготовке 3 декабря 2026 года. Ссылки — справочник для наставника и следующих шагов. Первое знакомство проходит по русским объяснениям курса: официальный Python tutorial предполагает общий опыт программирования.

- [Python tutorial](https://docs.python.org/3/tutorial/) — типы, условия, циклы, функции и ошибки.
- [Python venv](https://docs.python.org/3/library/venv.html) — изолированные окружения.
- [pandas: первые действия с таблицами](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html) — чтение, выбор строк, группировка, соединения, даты и графики.
- [JupyterLab: ноутбуки](https://jupyterlab.readthedocs.io/en/stable/user/notebook.html) — ячейки, выполнение и работа с документом.
- [JupyterHub](https://jupyterhub.readthedocs.io/en/stable/) — пользовательские среды через общий сервис.
- [PySpark 3.5.7: установка](https://spark.apache.org/docs/3.5.7/api/python/getting_started/install.html) — требования учебной версии.
- [Spark SQL](https://spark.apache.org/docs/3.5.7/sql-programming-guide.html) — SQL и DataFrame API.
- [PySpark DataFrame quickstart](https://spark.apache.org/docs/3.5.7/api/python/getting_started/quickstart_df.html) — схемы, преобразования и действия.
- [toPandas](https://spark.apache.org/docs/3.5.7/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.toPandas.html) — перенос результата в память driver.
- [Git: книга](https://git-scm.com/book/ru/v2) — история, ветки и удалённые репозитории.
- [GitHub: Hello World](https://docs.github.com/en/get-started/using-github/hello-world) — репозиторий, ветка, commit и pull request.
- [VS Code: Python environments](https://code.visualstudio.com/docs/python/environments) — выбор интерпретатора и окружения.
- [VS Code: Jupyter](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) — ядра и выполнение ноутбуков.
- [statsmodels: сглаживание](https://www.statsmodels.org/stable/examples/notebooks/generated/exponential_smoothing.html) — учебный пример прогнозной модели.

SQLite выбран как независимая площадка для начального SQL. Он не заменяет Spark. Версии библиотек зафиксированы для учебного воспроизведения; корпоративная среда может отличаться. Курс не включает администрирование JupyterHub, настройку кластера, сложную оптимизацию Spark и разработку производственных прогнозных систем.
