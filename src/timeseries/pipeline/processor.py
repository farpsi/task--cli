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

    @count_calls
    @log_calls
    def process(self, *transforms):
        """Применяет преобразования последовательно.

        Принимает как отдельные функции (`process(f1, f2)`),
        так и список/кортеж (`process([f1, f2])`),
        так и одну функцию-обёртку (`process(combined)`).
        """
        # Если передали список/кортеж — распаковываем
        if len(transforms) == 1 and isinstance(transforms[0], (list, tuple)):
            transforms = tuple(transforms[0])

        result = self.records
        for transform in transforms:
            if not callable(transform):
                raise TypeError(f"Ожидалась функция, получено: {transform!r}")
            result = transform(result)

        self.records = result
        return self.records