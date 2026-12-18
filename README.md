# timeseries-cli

Консольная утилита для обработки временных рядов (вариант №8).

Итоговый проект по курсу "Программирование на Python", ИТМО.
- **Автор: Петрова Алёна**
- **Группа: ИТ-3**
- **Репозиторий: https://github.com/farpsi/task--cli**

## Установка

```
git clone https://github.com/farpsi/task--cli.git
cd task--cli
```

## Описание предметной области

Утилита принимает временной ряд в формате JSON или CSV (`{"date": "YYYY-MM-DD", "value": float}`), выполняет фильтрацию по диапазону дат и минимальному значению, сглаживает ряд скользящим средним, считает статистику (среднее, минимум, максимум, тренд) и агетирует данные по месяцам.

## Структура каталогов

```
timeseries-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── pytest.ini
├── .gitignore
├── main.py                  # CLI (argparse)
├── data/
│   ├── timeseries.json      # пример входных данных
│   ├── timeseries.csv       # пример CSV (опционально)
│   ├── output.json          # результат (в .gitignore)
│   └── app.log              # лог (в .gitignore)
├── scripts/
│   ├── gen_large_data.py    # генератор большого ряда
│   ├── profile_report.py    # cProfile с фильтром по проекту
│   └── timeit_benchmark.py  # timeit-сравнение оптимизаций
├── src/
│   └── timeseries/
│       ├── __init__.py      # реэкспорт + __version__
│       ├── logger.py        # setup_logging (консоль + файл)
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
    └── demo_usage.sh
```
    
## Аргументы CLI
 
| Аргумент | Короткий | Обязательный | Тип | Назначение |
|---|---|---|---|---|
| --input | -i | да | str | путь к входному файлу (.json / .csv) |
| --output | -o | нет | str | путь к выходному JSON-файлу |
| --mode| - | да | str | режим работы: process, analyze, stats |
| --verbose | - | нет | flag | включает уровень DEBUG |
| --start-date| - | нет | str | начало диапазона дат (YYYY-MM-DD) |
| --end-date | - | нет | str | конец диапазона дат (YYYY-MM-DD) |
| --min-value | - | нет | float | минимальное значение value |
| --window | - | нет | int | размер окна скользящего среднего (по умолчанию 3) |

## Формат входного файла

JSON(data/timrseries.json)

```
[
  {"date": "2026-12-01", "value": 20.5},
  {"date": "2026-12-02", "value": 22.0},
  {"date": "2026-12-03", "value": 19.8},
  {"date": "2026-12-04", "value": 21.3},
  {"date": "2026-12-05", "value": 23.1}
]
```

CSV(data/timeseries.csv)

```
date,value
2026-12-01,20.5
2026-12-02,22.0
2026-12-03,19.8
```

## Примеры запуска

1. Обработка: фильтрация по датам + скользящее среднее + запись в файл
``` python main.py -i data/timeseries.json --mode process --start-date 2026-12-02 --end-date 2026-12-05 --window 3 --output data/output.json ```

2. Анализ: статистика с фильтром по минимальному значению
``` python main.py -i data/timeseries.json --mode analyze --min-value 21.0 ```

3. Статистика по месяцам + сглаживание + подробный лог
``` python main.py -i data/timeseries.json --mode stats --window 3 --verbose ```

4. Работа с CSV
``` python main.py -i data/timeseries.csv --mode analyze --min-value 21.0 ```

5. Справка
``` python main.py --help ```

## Логирование
Логи пишутся одновременно в консоль и в файл data/app.log (режим append). Уровни: DEBUG, INFO, WARNING, ERROR. Флаг --verbose переключает уровень с INFO на DEBUG.

## Тесты и покрытия
```
pip install -r requirements.txt
pytest -v
coverage run -m pytest
coverage report -m
```
## Профилирование и оптимизация

Генерация большого ряда для замеров
``` python scripts/gen_large_data.py ```

cProfile только по функциям проекта (без библиотек)
```python scripts/profile_report.py -i data/timeseries_large.json --mode process --window 50 --output data/output_large.json ```

timeit: сравнение O(n*w) и O(n) (deque)
``` python scripts/timeit_benchmark.py ```

Стандартный запуск
``` python -m cProfile -s cumtime main.py -i data/timeseries.json --mode process --output data/output.json --window 3 ```

## Лицензия
MIT ( см. LICENSE )
