"""Фабрики-замыкания."""
from .transformers import (
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)

__all__ = [
    "create_date_range_filter",
    "create_value_threshold_filter",
    "create_moving_average",
    "create_pipeline",
]