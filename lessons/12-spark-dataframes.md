# 12. PySpark: работа через методы DataFrame

[На главную](../README.md) · [Маршрут](../docs/route.md) · [Мой прогресс](../PROGRESS.md)

**Время:** 3–4 занятия по 30–45 минут. **До начала:** уроки 03 и 09; подготовленный Spark.

Одну задачу Spark можно описать SQL-запросом или цепочкой методов DataFrame. Представь два способа заказать одинаковый обед: написать записку целиком или последовательно выбрать блюда в форме. Важно понимать результат операций, а не запоминать все методы сразу.

Сначала выбери столбцы, затем строки, добавь вычисление, сгруппируй и присоедини справочник. Сверяй каждый шаг с уже знакомым SQL.

**Практика:** открой [`12-spark-dataframes.ipynb`](../notebooks/12-spark-dataframes.ipynb). На GitHub это просмотр; выполнение — в JupyterLab или VS Code. Сначала читай этот урок, затем повторяй код в ноутбуке.

Для выполнения нужен профиль Spark и Java 17: [инструкция](../docs/setup-spark.md). SQL без Spark выполняется в уроке 02; это отдельный учебный режим, а не работающий PySpark.

## 1. Выбор и фильтрация
`F` — короткое имя модуля функций Spark. `F.col("units")` означает столбец таблицы. В Python сравнение — `==`; SQL-строка использовала `=`. Не смешивай столбец Spark с обычной переменной Python.

```python
from coursekit import start_spark
from pyspark.sql import functions as F
spark = start_spark()
sales = spark.table("sales")
north = sales.select("date", "store_id", "product_id", "units", "price").filter(F.col("store_id") == "north")
north.show()
```

## 2. Новый столбец и типы
withColumn создаёт новый DataFrame с добавленным или заменённым столбцом; исходная переменная не меняется сама. to_date превращает известный формат строки в дату. cast меняет тип; после преобразования обязательно проверяй новые пропуски.

```python
prepared = sales.withColumn("revenue", F.col("units") * F.col("price"))
prepared = prepared.withColumn("sale_date", F.to_date("date", "yyyy-MM-dd"))
prepared.printSchema()
prepared.select("sale_date", "revenue").show(3)
```

## 3. Группировка и имена
agg содержит вычисления для каждой группы. alias задаёт название столбца. Без orderBy строки результата не обязаны идти в определённом порядке.

```python
totals = prepared.groupBy("store_id").agg(
    F.sum("units").alias("total_units"),
    F.sum("revenue").alias("revenue")
).orderBy("store_id")
totals.show()
```

## 4. Соединение и условие
Для справочника сначала проверяем уникальность ключа. В Spark join сам не имеет аналога pandas validate, поэтому такую проверку пишем отдельно. when/otherwise — условие для каждой строки, похожее на CASE.

```python
products = spark.table("products")
assert products.groupBy("product_id").count().filter(F.col("count") > 1).count() == 0
joined = sales.join(products, on="product_id", how="left")
joined = joined.withColumn("status", F.when(F.col("units") == 0, F.lit("Нет продаж")).otherwise(F.lit("Есть продажи")))
joined.select("product_name", "units", "status").show()
assert joined.count() == sales.count()
```

## Задания
Обычная последовательность: уровень 1 → проверка → уровень 2. Уровень 3 можно оставить на следующий день. Номер уровня — сложность задачи, а не оценка твоих способностей.

### Уровень 1
Посчитай число строк north через метод DataFrame.

**Ожидаемый результат:** `4`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

north.count().

</details>

### Уровень 2
Получите сумму revenue для всех магазинов через agg.

**Ожидаемый результат:** `3870`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

prepared.agg(F.sum("revenue").alias("n")).first()["n"].

</details>

### Уровень 3
Сколько строк имеют status «Нет продаж»?

**Ожидаемый результат:** `1`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

Отфильтруй joined по статусу и посчитай.

</details>

## Проверь понимание
Когда создаётся новый DataFrame? Почему функции Spark вызываем через F? Какие проверки нужны до и после join?

**Когда закончить:** можешь объяснить пример и выполнить уровень 1 с памяткой. Если устала — остановись здесь; перечитывать всё подряд не требуется.

[Подсказки и решения](../solutions/12-spark-dataframes.md) · [Частые проблемы](../docs/troubleshooting.md) · [Отметить прогресс](../PROGRESS.md)

[← Предыдущий](../lessons/11-sql-next.md) · [Следующий →](../lessons/13-spark-execution.md)
