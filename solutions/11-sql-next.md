# Решения: SQL: условия, CTE и оконные функции

[Вернуться к уроку](../lessons/11-sql-next.md)

Сначала попробуй выполнить задание сама. Ниже разобран один из возможных способов.

### Уровень 1
Сколько магазинов имеют SUM(units) > 25?

**Ожидаемый результат:** `1`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

Возьми число строк запроса с HAVING.

</details>

```python
answer_1 = len(query("SELECT store_id FROM sales GROUP BY store_id HAVING SUM(units) > 25"))
```

north = 33, south = 21.

### Уровень 2
Какой product_id имеет наибольшую сумму units?

**Ожидаемый результат:** `milk`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Группировка по товару, сортировка суммы по убыванию, LIMIT 1.

</details>

```python
answer_2 = query("SELECT product_id, SUM(units) AS n FROM sales GROUP BY product_id ORDER BY n DESC, product_id LIMIT 1").iloc[0]["product_id"]
```

Молоко — 39, хлеб — 15.

### Уровень 3
На сколько выросли общие продажи второго дня относительно первого?

**Ожидаемый результат:** `8`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

В daily возьми change второй строки.

</details>

```python
answer_3 = int(daily.iloc[1]["change"])
```

31 − 23 = 8. Первое значение change отсутствует, потому что предыдущего дня в наборе нет.
