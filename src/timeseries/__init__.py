"""Пакет для обработки временных рядов."""
__version__ = "0.1.0"

from .logger import setup_logging
from .decorators.tools import log_calls, count_calls, measure_time
from .factories.transformers import (
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)
from .analyzers.analyzer import TimeSeries
from .pipeline.processor import Pipeline

__all__ = [
    "__version__",
    "setup_logging",
    "log_calls",
    "count_calls",
    "measure_time",
    "create_date_range_filter",
    "create_value_threshold_filter",
    "create_moving_average",
    "create_pipeline",
    "TimeSeries",
    "Pipeline",
]