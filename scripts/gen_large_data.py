"""Генерация большого временного ряда для профилирования."""
import json
from pathlib import Path


def main():
    records = [
        {
            "date": f"2026-{1 + (i // 28) % 12:02d}-{1 + i % 28:02d}",
            "value": round(20.0 + (i % 50) * 0.1, 2),
        }
        for i in range(10000)
    ]
    output = Path("data/timeseries_large.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8")
    print(f"Сгенерировано {len(records)} записей: {output}")


if __name__ == "__main__":
    main()