# SQL и PySpark

[Все памятки](README.md)

```sql
SELECT store_id, SUM(units) AS total
FROM sales
WHERE date >= '2026-10-01'
GROUP BY store_id
ORDER BY total DESC;
```

SELECT — столбцы, FROM — источник, WHERE — строки до группировки, GROUP BY — группы, HAVING — фильтр групп, ORDER BY — порядок. LEFT JOIN сохраняет строки слева. Отсутствие значения проверяется IS NULL.

```python
result = spark.sql("SELECT store_id, SUM(units) AS total FROM sales GROUP BY store_id")
result.show(5)
result.printSchema()
from pyspark.sql import functions as F
result2 = spark.table("sales").groupBy("store_id").agg(F.sum("units").alias("total"))
```

SQL и DataFrame API описывают задачу; действия show/count/collect/запись запускают вычисление. collect и toPandas переносят результат к driver. Ограничивай и агрегируй перед переносом. Spark-запись может создать папку из файлов. Функции дат SQLite и Spark различаются.
