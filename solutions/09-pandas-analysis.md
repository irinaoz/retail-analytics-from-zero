# Решения: pandas: группировки, соединения и Excel

[Вернуться к уроку](../lessons/09-pandas-analysis.md)

Сначала попробуй выполнить задание сама. Ниже разобран один из возможных способов.

### Уровень 1
Посчитай общее количество хлеба.

**Ожидаемый результат:** `15`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

Фильтр product_id = bread; сумма units.

</details>

```python
answer_1 = int(sales.loc[sales["product_id"] == "bread", "units"].sum())
```

5 + 0 + 6 + 4 = 15.

### Уровень 2
Из summary получи выручку магазина north.

**Ожидаемый результат:** `2310`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Выбери нужную строку, столбец revenue и первое значение через iloc[0].

</details>

```python
answer_2 = int(summary.loc[summary["store_id"] == "north", "revenue"].iloc[0])
```

Группировка сохранила сумму исходной выручки по магазину.

### Уровень 3
Проверь, совпадает ли сумма выручки после чтения Excel с исходной таблицей.

**Ожидаемый результат:** `True`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

Сравни back["revenue"].sum() и sales["revenue"].sum().

</details>

```python
answer_3 = bool(back["revenue"].sum() == sales["revenue"].sum())
```

Проверяем содержимое выгрузки, а не только наличие файла.
