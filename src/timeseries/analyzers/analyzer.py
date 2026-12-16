"""Класс временного ряда."""
import json
from pathlib import Path

from ..decorators.tools import log_calls, count_calls, measure_time


class TimeSeries:
    """Временной ряд: список записей date/value."""

    def __init__(self, records=None):
        self.records = list(records or [])

    def __len__(self):
        return len(self.records)

    def __str__(self):
        return f"TimeSeries(records={len(self.records)})"

    def __getitem__(self, index):
        return self.records[index]

    def __iter__(self):
        return iter(self.records)

    def __call__(self, records):
        self.records = list(records)
        return self

    @classmethod
    def from_json(cls, path):
        """Альтернативный конструктор из JSON."""
        path = Path(path)
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return cls(data)

    @classmethod
    def from_records(cls, records):
        """Альтернативный конструктор из списка словарей."""
        return cls(records)

    @log_calls
    @count_calls
    @measure_time
    def analyze(self):
        """Статистика по значениям."""
        if not self.records:
            raise ValueError("Пустой временной ряд")

        values = [item["value"] for item in self.records]
        return {
            "count": len(values),
            "mean": round(sum(values) / len(values), 3),
            "min": min(values),
            "max": max(values),
            "trend": "up" if values[-1] > values[0] else "down",
        }