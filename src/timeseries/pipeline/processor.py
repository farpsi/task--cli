"""Класс-конвейер обработки временного ряда."""
from ..decorators.tools import log_calls, count_calls


class Pipeline:
    """Применяет преобразования к списку записей."""

    def __init__(self, records=None):
        self.records = list(records or [])

    def __len__(self):
        return len(self.records)

    def __iter__(self):
        return iter(self.records)

    def __str__(self):
        return f"Pipeline(records={len(self.records)})"

    def __call__(self, records):
        self.records = list(records)
        return self

    @log_calls
    @count_calls
    def process(self, transforms):
        """Применяет список преобразований последовательно."""
        result = self.records
        for transform in transforms:
            result = transform(result)
        self.records = result
        return self.records