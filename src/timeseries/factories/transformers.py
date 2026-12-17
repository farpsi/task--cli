"""Фабрики-замыкания для временных рядов."""


def create_date_range_filter(start_date, end_date):
    """Фильтр по диапазону дат."""
    def apply(records):
        return [
            item for item in records
            if start_date <= item["date"] <= end_date
        ]
    return apply


def create_value_threshold_filter(min_value):
    """Фильтр по минимальному значению."""
    def apply(records):
        return [
            item for item in records
            if item["value"] >= min_value
        ]
    return apply


from collections import deque


def create_moving_average(window_size: int):
    """Скользящее среднее: добавляет поле moving_average.

    Оптимизировано через скользящую сумму (O(n) вместо O(n*w)).

    Args:
        window_size: размер окна, должен быть > 0.

    Raises:
        ValueError: если window_size <= 0.
    """
    if not isinstance(window_size, int) or isinstance(window_size, bool):
        raise ValueError("window_size должен быть целым числом")
    if window_size <= 0:
        raise ValueError("window_size должен быть > 0")

    def apply(records):
        result = []
        window_deque = deque()
        window_sum = 0.0

        for item in records:
            value = item["value"]
            if len(window_deque) == window_size:
                window_sum -= window_deque.popleft()
            window_deque.append(value)
            window_sum += value
            ma = window_sum / len(window_deque)
            result.append({**item, "moving_average": round(ma, 3)})

        return result

    return apply

def create_pipeline(transforms):
    """Объединяет преобразования в конвейер."""
    def apply(records):
        result = list(records)
        for transform in transforms:
            result = transform(result)
        return result
    return apply