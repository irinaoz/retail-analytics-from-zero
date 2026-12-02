# Решения: День 2: вспоминаем SQL на маленьких таблицах

[Вернуться к уроку](../lessons/02-sql.md)

Сначала попробуй выполнить задание сама. Ниже разобран один из возможных способов.

### Уровень 1
Сколько всего единиц продано в sales?

**Ожидаемый результат:** `54`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

SELECT SUM(units) AS total FROM sales; возьми первую ячейку результата.

</details>

```python
answer_1 = int(query("SELECT SUM(units) AS total FROM sales").iloc[0, 0])
```

SUM складывает количество. COUNT(*) дал бы 8 строк.

### Уровень 2
Сколько единиц молока продано во всех магазинах?

**Ожидаемый результат:** `39`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Фильтр product_id = 'milk' выполняется перед суммированием.

</details>

```python
answer_2 = int(query("SELECT SUM(units) FROM sales WHERE product_id = 'milk'").iloc[0, 0])
```

Складываем 10, 8, 12 и 9.

### Уровень 3
Сколько строк получится при соединении sales со справочником products_duplicate по product_id?

**Ожидаемый результат:** `12`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

COUNT(*) после LEFT JOIN. Четыре строки молока получат по два совпадения.

</details>

```python
answer_3 = int(query("SELECT COUNT(*) FROM sales s LEFT JOIN products_duplicate p ON s.product_id = p.product_id").iloc[0, 0])
```

4 строки хлеба + 4 × 2 строки молока = 12. Перед соединением было 8.
