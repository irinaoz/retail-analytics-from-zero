# pandas

[Все памятки](README.md)

```python
import pandas as pd
df = pd.read_csv(DATA / "sales_tiny.csv")
df.head()                                      # первые строки
df.dtypes                                      # типы
df.isna().sum()                                # пропуски
df.duplicated(["date", "store_id", "product_id"]).sum()
selected = df[df["store_id"] == "north"].copy()
selected["revenue"] = selected["units"] * selected["price"]
total = df.groupby("store_id", as_index=False)["units"].sum()
df.to_csv(RESULTS / "example.csv", index=False, encoding="utf-8-sig")
```

Перед merge проверь ключи и выбери validate: one_to_one или many_to_one. После — число строк, пропуски и контрольную сумму. Не заменяй пропуск нулём и не удаляй повторы без условий задачи. Для Excel используй to_excel/read_excel и openpyxl.

Типы: `int64` — целые числа; `float64` — дробные; `string` — текст; `object` — общий тип, часто текст или смешанные значения; `datetime64[...]` — даты/время. Тип object сам по себе не доказывает ошибку, но стоит посмотреть несколько значений.

`iloc[0]` выбирает первую строку по позиции; `iloc[0, 0]` — первую ячейку. `loc[условие, "units"]` выбирает нужные строки и столбец по имени.
