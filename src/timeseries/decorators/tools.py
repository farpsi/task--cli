"""Декораторы: @log_calls, @count_calls, @measure_time."""
import functools
import logging
import time

logger = logging.getLogger(__name__)


def log_calls(func):
    """Логирует вызов функции, аргументы и результат на уровне DEBUG."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s args=%r kwargs=%r", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("Результат %s: %r", func.__name__, result)
        return result
    return wrapper


def count_calls(func):
    """Считает количество вызовов функции в атрибуте .calls."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def measure_time(func):
    """Новый декоратор: измеряет время выполнения функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.info("%s выполнена за %.6f сек", func.__name__, elapsed)
        return result
    return wrapper