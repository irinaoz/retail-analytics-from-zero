# 11. SQL: условия, CTE и оконные функции

[На главную](../README.md) · [Маршрут](../docs/route.md) · [Мой прогресс](../PROGRESS.md)

**Время:** 4–5 занятий по 30–45 минут. **До начала:** урок 02; уроки 06 и 09 помогут читать логику.

Каждое занятие добавляет один инструмент: CASE, фильтр групп, CTE, даты и пропуски, затем окна. Если запрос стал длинным, сначала сформулируй промежуточную таблицу словами. CTE позволяет дать ей имя и читать расчёт по шагам.

Упражнения выполняются в SQLite. Основная логика переносится в Spark SQL, но функции дат могут отличаться. В SQLite дата хранится текстом ISO и используется date(...); в Spark есть тип DATE, to_date(), date_add() и другие функции. Сверяй диалект перед переносом.

**Практика:** открой [`11-sql-next.ipynb`](../notebooks/11-sql-next.ipynb). На GitHub это просмотр; выполнение — в JupyterLab или VS Code. Сначала читай этот урок, затем повторяй код в ноутбуке.

## 1. CASE и COALESCE
CASE — SQL-развилка. COALESCE берёт первое не-NULL значение. Подставлять ноль можно только по смыслу задачи; здесь заменяем отсутствующее название на текст «Нет названия», сохраняя различие от настоящего товара.

```python
import pandas as pd
from coursekit import sql_connection
con = sql_connection()
def query(text):
    return pd.read_sql_query(text, con)
query("""
SELECT product_id, units,
       CASE WHEN units = 0 THEN 'Нет продаж' ELSE 'Есть продажи' END AS status
FROM sales
ORDER BY date, store_id, product_id
""")
```

## 2. WHERE и HAVING
WHERE убирает исходные строки до группировки, HAVING — целые группы после расчёта. Найдём магазины с суммой продаж больше 25. Ожидаем только north с 33.

```python
query("""
SELECT store_id, SUM(units) AS total
FROM sales
GROUP BY store_id
HAVING SUM(units) > 25
ORDER BY total DESC
""")
```

## 3. CTE и подзапрос
`WITH totals AS (...)` задаёт промежуточную таблицу в пределах одного запроса. Она не сохраняется автоматически в базе. Здесь сначала считаем товары, затем выбираем самый продаваемый. Подзапрос может выполнять похожую роль, но CTE часто удобнее читать.

```python
query("""
WITH totals AS (
    SELECT product_id, SUM(units) AS total
    FROM sales GROUP BY product_id
)
SELECT product_id, total FROM totals
ORDER BY total DESC, product_id
LIMIT 1
""")
```

## 4. Окно сохраняет строки
GROUP BY уменьшает число строк. Оконная функция добавляет показатель к уже полученным строкам. LAG берёт значение предыдущего дня. OVER задаёт порядок. У первой строки предыдущего дня нет — будет NULL. В большой задаче PARTITION BY store_id разделяет независимые ряды магазинов.

```python
daily = query("""
WITH daily AS (
    SELECT date, SUM(units) AS total FROM sales GROUP BY date
)
SELECT date, total, LAG(total) OVER (ORDER BY date) AS previous_total,
       total - LAG(total) OVER (ORDER BY date) AS change
FROM daily ORDER BY date
""")
print(daily)
```

## Задания
Обычная последовательность: уровень 1 → проверка → уровень 2. Уровень 3 можно оставить на следующий день. Номер уровня — сложность задачи, а не оценка твоих способностей.

### Уровень 1
Сколько магазинов имеют SUM(units) > 25?

**Ожидаемый результат:** `1`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

Возьми число строк запроса с HAVING.

</details>

### Уровень 2
Какой product_id имеет наибольшую сумму units?

**Ожидаемый результат:** `milk`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Группировка по товару, сортировка суммы по убыванию, LIMIT 1.

</details>

### Уровень 3
На сколько выросли общие продажи второго дня относительно первого?

**Ожидаемый результат:** `8`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

В daily возьми change второй строки.

</details>

## Проверь понимание
Чем WHERE отличается от HAVING? Когда удобен CTE? Чем оконная функция отличается от GROUP BY? Почему LAG требует осмысленного порядка?

**Когда закончить:** можешь объяснить пример и выполнить уровень 1 с памяткой. Если устала — остановись здесь; перечитывать всё подряд не требуется.

[Подсказки и решения](../solutions/11-sql-next.md) · [Частые проблемы](../docs/troubleshooting.md) · [Отметить прогресс](../PROGRESS.md)

[← Предыдущий](../lessons/10-charts.md) · [Следующий →](../lessons/12-spark-dataframes.md)
