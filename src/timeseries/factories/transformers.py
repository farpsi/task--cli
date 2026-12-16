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


def create_moving_average(window_size: int):
    """Скользящее среднее: добавляет поле moving_average.

    Args:
        window_size: размер окна, должен быть > 0.

    Raises:
        ValueError: если window_size <= 0 (проверяется сразу при создании).
    """
    if not isinstance(window_size, int):
        raise ValueError("window_size должен быть целым числом")
    if window_size <= 0:
        raise ValueError("window_size должен быть > 0")

    def apply(records):
        # защита на случай, если apply вызвали отдельно от фабрики
        if window_size <= 0:
            raise ValueError("window_size должен быть > 0")

        result = []
        values = []

        for item in records:
            values.append(item["value"])
            window = values[-window_size:]
            ma = sum(window) / len(window)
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