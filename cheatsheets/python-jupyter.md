# Jupyter и Python

[Все памятки](README.md)

| Действие | Как сделать |
|---|---|
| Выполнить ячейку | Shift+Enter |
| Сохранить документ | Ctrl+S |
| Остановить расчёт | Interrupt Kernel / кнопка остановки |
| Проверить воспроизводимость | Restart Kernel and Run All Cells |
| Посмотреть тип | type(value) |
| Посмотреть исполнителя | import sys; print(sys.executable) |
| Посмотреть текущую папку | Path.cwd() после from pathlib import Path |

```python
forecast = 100                 # присвоить значение
same = forecast == 100         # сравнить
label = "Прогноз"              # текст
values = [10, 12, 8]           # список
first = values[0]              # первый элемент
total = sum(values)            # сумма
if forecast > 0:
    print(label, forecast)     # отступ имеет значение
```

Ошибка после перезапуска часто означает, что не выполнена ячейка с исходными переменными. Видимый старый вывод не доказывает наличие переменных в памяти.
