"""Проверка среды: python scripts/check_environment.py [--spark] [--forecast]."""
import argparse, importlib, subprocess, sys, os
parser = argparse.ArgumentParser()
parser.add_argument("--spark", action="store_true")
parser.add_argument("--forecast", action="store_true")
args = parser.parse_args()
print("Python:", sys.version.split()[0], sys.executable)
failed = sys.version_info[:2] not in [(3, 11), (3, 12)]
if failed: print("Курс проверяется на Python 3.11/3.12. Выбери совместимое окружение.")
modules = ["pandas", "numpy", "openpyxl", "jupyterlab", "ipykernel"]
if args.spark: modules += ["pyspark"]
if args.forecast: modules += ["matplotlib", "statsmodels"]
for name in modules:
    try:
        module=importlib.import_module(name)
        print("OK", name, getattr(module, "__version__", ""))
    except Exception as error:
        failed=True; print("НЕТ", name, str(error))
if args.spark:
    from pathlib import Path
    java=str(Path(os.environ["JAVA_HOME"])/"bin"/"java.exe") if os.name=="nt" and os.environ.get("JAVA_HOME") else "java"
    try:
        completed=subprocess.run([java,"-version"],capture_output=True,text=True,timeout=15)
        print(completed.stderr or completed.stdout)
        if completed.returncode: failed=True
    except Exception as error:
        failed=True; print("Java не проверена:",error)
    print("Затем выполни настоящий запрос в уроке 03: проверка импорта ещё не запускает Spark.")
print("Есть проблемы — см. docs/setup.md" if failed else "Основные библиотеки доступны. Открой первый ноутбук.")
sys.exit(1 if failed else 0)
