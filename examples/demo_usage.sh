#!/usr/bin/env bash
# Демонстрация работы утилиты timeseries-cli

set -e

echo "=== 1. Process: фильтрация + скользящее среднее ==="
python main.py -i data/timeseries.json --mode process \
    --start-date 2026-12-02 --end-date 2026-12-05 \
    --window 3 --output data/output.json --verbose

echo "=== 2. Analyze: статистика с фильтром по значению ==="
python main.py -i data/timeseries.json --mode analyze --min-value 21.0

echo "=== 3. Stats: агрегация по месяцам ==="
python main.py -i data/timeseries.json --mode stats

echo "=== 4. Help ==="
python main.py --help