"""Сравнение O(n*w) и O(n) реализаций скользящего среднего через timeit."""
import timeit
from collections import deque
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.timeseries.factories.transformers import create_moving_average


def moving_average_old(records, window):
    result = []
    values = []
    for item in records:
        values.append(item["value"])
        w = values[-window:]
        result.append({**item, "moving_average": round(sum(w) / len(w), 3)})
    return result


def moving_average_new(records, window):
    return create_moving_average(window)(records)


def bench(name, func, data, window, number=500):
    t = timeit.timeit(lambda: func(data, window), number=number)
    print(f"{name:<25} {t / number * 1_000_000:>10.3f} µs/вызов")


def main():
    data = [
        {"date": f"2026-12-{1 + i % 28:02d}", "value": 20.0 + (i % 30) * 0.1}
        for i in range(1000)
    ]
    print(f"Замер на {len(data)} записях, окно=30")
    bench("old (O(n*w))", moving_average_old, data, 30)
    bench("new (O(n) deque)", moving_average_new, data, 30)


if __name__ == "__main__":
    main()