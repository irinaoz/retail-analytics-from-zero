# Решения: PySpark: работа через методы DataFrame

[Вернуться к уроку](../lessons/12-spark-dataframes.md)

Сначала попробуй выполнить задание сама. Ниже разобран один из возможных способов.

### Уровень 1
Посчитай число строк north через метод DataFrame.

**Ожидаемый результат:** `4`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

north.count().

</details>

```python
answer_1 = north.count()
```

count() выполняет расчёт и возвращает число.

### Уровень 2
Получите сумму revenue для всех магазинов через agg.

**Ожидаемый результат:** `3870`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

prepared.agg(F.sum("revenue").alias("n")).first()["n"].

</details>

```python
answer_2 = int(prepared.agg(F.sum("revenue").alias("n")).first()["n"])
```

Сверяем с SQL и pandas: результат совпадает.

### Уровень 3
Сколько строк имеют status «Нет продаж»?

**Ожидаемый результат:** `1`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

Отфильтруй joined по статусу и посчитай.

</details>

```python
answer_3 = joined.filter(F.col("status") == "Нет продаж").count()
```

Одна строка с нулём — хлеб Южного магазина за первый день.
