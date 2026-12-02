# 09. pandas: группировки, соединения и Excel

[На главную](../README.md) · [Маршрут](../docs/route.md) · [Мой прогресс](../PROGRESS.md)

**Время:** 3 занятия по 30–45 минут. **До начала:** уроки 02 и 08.

Теперь собираем из отдельных строк короткую сводку. Это похоже на сводную таблицу Excel: выбираем, по чему сгруппировать, и что сложить. Затем добавляем понятные названия из справочника.

Порядок действий: выбрать нужный период → проверить ключи → посчитать показатели → добавить названия → сохранить → открыть обратно и сверить.

**Практика:** открой [`09-pandas-analysis.ipynb`](../notebooks/09-pandas-analysis.ipynb). На GitHub это просмотр; выполнение — в JupyterLab или VS Code. Сначала читай этот урок, затем повторяй код в ноутбуке.

## 1. Группировка и именование результата
`groupby("store_id")` собирает строки по магазину. В `agg` записано: total_units берётся из units через sum, revenue — из revenue через sum. `as_index=False` оставляет store_id обычным столбцом. Это удобнее для последующего соединения и выгрузки.

```python
import pandas as pd
sales = pd.read_csv(DATA / "sales_tiny.csv")
sales["revenue"] = sales["units"] * sales["price"]
summary = sales.groupby("store_id", as_index=False).agg(
    total_units=("units", "sum"), revenue=("revenue", "sum")
)
summary = summary.sort_values("revenue", ascending=False)
print(summary)
```

## 2. Добавляем названия, проверяя ключ
`many_to_one` означает: многим строкам продаж соответствует одна строка справочника. Это ожидаемая связь товара со справочником. Проверка не гарантирует, что название верно по смыслу, но ловит неоднозначный ключ.

Перед merge сверяем пропуски в ключах. В pandas пустые ключи могут совпасть друг с другом; это отличается от обычного поведения SQL NULL в условии равенства.

```python
products = pd.read_csv(DATA / "products.csv")
assert sales["product_id"].notna().all()
assert products["product_id"].notna().all()
joined = sales.merge(products, on="product_id", how="left", validate="many_to_one", indicator=True)
assert len(joined) == len(sales)
assert (joined["_merge"] == "both").all()
print(joined[["product_name", "units"]].head())
```

## 3. Сводная таблица
Строки сводной — магазины, столбцы — товары, значения — сумма количества. `fill_value=0` здесь относится к отсутствующей ячейке сводной, а не исправляет неизвестные исходные продажи. Исходные данные сначала должны пройти проверку.

```python
pivot = sales.pivot_table(index="store_id", columns="product_id", values="units", aggfunc="sum", fill_value=0)
print(pivot)
```

## 4. Excel и повторное чтение
Для xlsx нужна библиотека openpyxl. Записываем два листа. Не меняем исходные CSV. После открытия проверь, что числовые поля остались числами и не появился лишний столбец с индексом. Для ручных корректировок оставляй отдельный столбец с причиной изменения.

```python
path = RESULTS / "sales_summary.xlsx"
with pd.ExcelWriter(path, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Магазины", index=False)
    pivot.to_excel(writer, sheet_name="Товары")
back = pd.read_excel(path, sheet_name="Магазины")
assert len(back) == 2
print(back)
```

## Задания
Обычная последовательность: уровень 1 → проверка → уровень 2. Уровень 3 можно оставить на следующий день. Номер уровня — сложность задачи, а не оценка твоих способностей.

### Уровень 1
Посчитай общее количество хлеба.

**Ожидаемый результат:** `15`. Сохрани ответ в переменную `answer_1`.

<details><summary>Нужна подсказка</summary>

Фильтр product_id = bread; сумма units.

</details>

### Уровень 2
Из summary получи выручку магазина north.

**Ожидаемый результат:** `2310`. Сохрани ответ в переменную `answer_2`.

<details><summary>Нужна подсказка</summary>

Выбери нужную строку, столбец revenue и первое значение через iloc[0].

</details>

### Уровень 3
Проверь, совпадает ли сумма выручки после чтения Excel с исходной таблицей.

**Ожидаемый результат:** `True`. Сохрани ответ в переменную `answer_3`.

<details><summary>Нужна подсказка</summary>

Сравни back["revenue"].sum() и sales["revenue"].sum().

</details>

## Проверь понимание
Когда нужен many_to_one, а когда one_to_one? Чем групповая сумма отличается от исходных строк? Что проверить после чтения Excel?

**Когда закончить:** можешь объяснить пример и выполнить уровень 1 с памяткой. Если устала — остановись здесь; перечитывать всё подряд не требуется.

[Подсказки и решения](../solutions/09-pandas-analysis.md) · [Частые проблемы](../docs/troubleshooting.md) · [Отметить прогресс](../PROGRESS.md)

[← Предыдущий](../lessons/08-pandas-cleaning.md) · [Следующий →](../lessons/10-charts.md)
