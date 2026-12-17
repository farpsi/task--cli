"""CLI для обработки временных рядов (вариант №8)."""
import argparse
import json
import logging
import sys
from pathlib import Path

from src.timeseries import (
    setup_logging,
    TimeSeries,
    Pipeline,
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Собирает парсер аргументов CLI."""
    parser = argparse.ArgumentParser(
        description="Обработчик временных рядов: фильтрация, сглаживание, статистика",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Примеры:\n"
            "  python main.py -i data/timeseries.json --mode process --window 3\n"
            "  python main.py -i data/timeseries.json --mode analyze --min-value 21\n"
            "  python main.py -i data/timeseries.json --mode stats --verbose"
        ),
    )
    parser.add_argument("-i", "--input", required=True, help="Входной JSON-файл")
    parser.add_argument("-o", "--output", help="Выходной JSON-файл")
    parser.add_argument(
        "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы",
    )
    parser.add_argument("--verbose", action="store_true", help="Уровень DEBUG")
    parser.add_argument("--start-date", help="Начальная дата (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="Конечная дата (YYYY-MM-DD)")
    parser.add_argument("--min-value", type=float, help="Минимальное значение value")
    parser.add_argument("--window", type=int, default=3, help="Окно сглаживания")
    return parser


def _apply_filters(series: TimeSeries, args) -> list:
    """Применяет общие фильтры по датам и значению."""
    transforms = []
    if args.start_date and args.end_date:
        transforms.append(create_date_range_filter(args.start_date, args.end_date))
    if args.min_value is not None:
        transforms.append(create_value_threshold_filter(args.min_value))

    if not transforms:
        return series.records

    pipeline = Pipeline(series.records)
    return pipeline.process(*transforms)


def _save_json(data, output_path: str) -> None:
    """Сохраняет данные в JSON-файл через pathlib."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    logger.info("Результат записан: %s", path)


def run(args) -> int:
    """Основная логика CLI. Возвращает код выхода."""
    input_path = Path(args.input)
    if not input_path.exists():
        logger.error("Файл не найден: %s", input_path)
        return 1

    try:
        suffix = input_path.suffix.lower()
        if suffix == ".json":
            series = TimeSeries.from_json(input_path)
        elif suffix == ".csv":
            series = TimeSeries.from_csv(input_path)
        else:
            logger.error("Неподдерживаемый формат файла: %s", suffix)
            return 2
    except json.JSONDecodeError as exc:
        logger.error("Ошибка разбора JSON: %s", exc)
        return 2
    except (OSError, ValueError) as exc:
        logger.error("Ошибка чтения файла: %s", exc)
        return 3

    try:
        filtered = _apply_filters(series, args)

        if args.mode == "process":
            transforms = [create_moving_average(args.window)]
            pipeline = Pipeline(filtered)
            data = pipeline.process(*transforms)

        elif args.mode == "analyze":
            filtered_series = TimeSeries.from_records(filtered)
            data = filtered_series.analyze()

        else:  # stats
            filtered_series = TimeSeries.from_records(filtered)
            if not filtered_series.records:
                logger.error("Нет данных для статистики")
                return 2
            if args.window and args.window > 1:
                pipeline = Pipeline(filtered_series.records)
                smoothed = pipeline.process(create_moving_average(args.window))
                filtered_series = TimeSeries.from_records(smoothed)
            data = filtered_series.group_by_month()

    except ValueError as exc:
        logger.error("Ошибка данных: %s", exc)
        return 2
    except Exception as exc:  # noqa: BLE001
        logger.exception("Непредвиденная ошибка: %s", exc)
        return 3

    if args.output:
        _save_json(data, args.output)
    else:
        logger.info("Результат: %s", data)

    return 0


def main() -> int:
    """Точка входа."""
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(verbose=args.verbose)
    return run(args)


if __name__ == "__main__":
    sys.exit(main())