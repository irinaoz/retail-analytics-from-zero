# Решения: День 2: тот же SQL в настоящем PySpark

[Вернуться к уроку](../lessons/03-spark-sql.md)

Сначала попробуй выполнить задание сама. Ниже разобран один из возможных способов.

### Уровень 1
Посчитай число строк в sales через SQL в Spark.

**Ожидаемый результат:** `8`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

SELECT COUNT(*) AS n FROM sales; результат — одна строка.

</details>

```python
answer_1 = int(spark.sql("SELECT COUNT(*) AS n FROM sales").first()["n"])
```

В память переносится только одна итоговая строка.

### Уровень 2
Посчитай единицы продаж магазина south через spark.sql().

**Ожидаемый результат:** `21`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Добавь WHERE перед суммированием.

</details>

```python
answer_2 = int(spark.sql("SELECT SUM(units) AS n FROM sales WHERE store_id = 'south'").first()["n"])
```

Получилось то же, что в pandas и SQLite: смысл задачи не изменился.

### Уровень 3
Вычисли выручку всех магазинов в SQL Spark.

**Ожидаемый результат:** `3870`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

SUM(units * price), а не SUM(units) * SUM(price).

</details>

```python
answer_3 = int(spark.sql("SELECT SUM(units * price) AS n FROM sales").first()["n"])
```

Каждая строка имеет свою цену и количество; сначала перемножаем их внутри строки.
