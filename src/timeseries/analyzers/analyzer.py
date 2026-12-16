"""Класс TimeSeries: временной ряд с магическими методами и @classmethod."""
import json
from pathlib import Path

from ..decorators.tools import log_calls, count_calls, measure_time


class TimeSeries:
    """Временной ряд: список записей вида {'date': 'YYYY-MM-DD', 'value': float}."""

    def __init__(self, records=None):
        """Создаёт временной ряд из списка записей."""
        self.records = list(records or [])

    def __len__(self):
        """Количество записей."""
        return len(self.records)

    def __str__(self):
        """Краткое представление."""
        return f"TimeSeries(records={len(self.records)})"

    def __getitem__(self, index):
        """Доступ по индексу."""
        return self.records[index]

    def __iter__(self):
        """Итерация по записям."""
        return iter(self.records)

    def __call__(self, records):
        """Заменяет содержимое и возвращает self (удобно для цепочек)."""
        self.records = list(records)
        return self

    @classmethod
    def from_json(cls, path):
        """Альтернативный конструктор: загрузка из JSON-файла."""
        path = Path(path)
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return cls(data)

    @classmethod
    def from_records(cls, records):
        """Альтернативный конструктор: создание из списка записей."""
        return cls(records)

    @count_calls
    @log_calls
    @measure_time
    def analyze(self):
        """Статистика по значениям временного ряда.

        Returns:
            dict с полями count, mean, min, max, trend.

        Raises:
            ValueError: если ряд пуст.
        """
        if not self.records:
            raise ValueError("Пустой временной ряд")

        values = [item["value"] for item in self.records]
        trend = "flat"
        if values[-1] > values[0]:
            trend = "up"
        elif values[-1] < values[0]:
            trend = "down"

        return {
            "count": len(values),
            "mean": round(sum(values) / len(values), 3),
            "min": min(values),
            "max": max(values),
            "trend": trend,
        }

    def group_by_month(self):
        """Группировка по месяцам (YYYY-MM) со статистикой по каждому.

        Returns:
            dict: {'YYYY-MM': {'count': int, 'mean': float,
                               'min': float, 'max': float}}

        Raises:
            ValueError: если ряд пуст.
        """
        if not self.records:
            raise ValueError("Пустой временной ряд")

        groups = {}
        for item in self.records:
            month = item["date"][:7]
            groups.setdefault(month, []).append(item["value"])

        result = {}
        for month, values in groups.items():
            result[month] = {
                "count": len(values),
                "mean": round(sum(values) / len(values), 3),
                "min": min(values),
                "max": max(values),
            }
        return result