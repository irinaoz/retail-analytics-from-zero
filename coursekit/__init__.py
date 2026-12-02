"""Маленькие служебные функции курса. Ученице не нужно изучать их в первый день."""
from pathlib import Path
import json, math, sqlite3, os, sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

def check(key, answer):
    """Проверяет только учебный ответ; None означает, что задача ещё не решена."""
    expected = json.loads((ROOT / "coursekit" / "answers.json").read_text(encoding="utf-8"))[key]
    if answer is None:
        print("Пока ответа нет. Замени None своим решением и запусти ячейку ещё раз.")
        return False
    if isinstance(expected,(int,float)) and not isinstance(expected,bool):
        ok = isinstance(answer,(int,float)) or hasattr(answer,"item")
        ok = ok and math.isclose(float(answer),float(expected),rel_tol=1e-7,abs_tol=1e-7)
    else:
        if hasattr(answer,"tolist"): answer=answer.tolist()
        ok = answer == expected
    if not ok:
        raise AssertionError(f"Пока не совпало. Получено: {answer!r}; ожидается: {expected!r}. Открой подсказку и проверь шаги.")
    print("Получилось! Теперь объясни своими словами, как ты получила ответ.")
    return True

def sql_connection():
    import pandas as pd
    con=sqlite3.connect(":memory:")
    for name,file in [("sales","sales_tiny.csv"),("forecast","forecast_tiny.csv"),("products","products.csv"),("products_duplicate","products_duplicate.csv")]:
        pd.read_csv(DATA/file).to_sql(name,con,index=False,if_exists="replace")
    return con

def start_spark():
    # Не устанавливает Java, не обращается к рабочему кластеру и не меняет системные настройки.
    os.environ.setdefault("SPARK_LOCAL_IP","127.0.0.1")
    os.environ["PYSPARK_PYTHON"]=sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"]=sys.executable
    from pyspark.sql import SparkSession
    spark=(SparkSession.builder.master("local[2]").appName("RetailLearningOnly")
           .config("spark.ui.enabled","false")
           .config("spark.sql.shuffle.partitions","2")
           .config("spark.sql.session.timeZone","UTC")
           .getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    # CSV читает сам Spark. Явная схема помогает не гадать о типах.
    schemas = {
        "sales": ("sales_tiny.csv", "date STRING, store_id STRING, product_id STRING, units LONG, price LONG"),
        "products": ("products.csv", "product_id STRING, product_name STRING, category STRING"),
        "forecast": ("forecast_tiny.csv", "date STRING, store_id STRING, product_id STRING, forecast_units LONG, issued_at STRING"),
    }
    for name, (file, schema) in schemas.items():
        spark.read.option("header", True).schema(schema).csv((DATA/file).as_uri()).createOrReplaceTempView(name)
    return spark
