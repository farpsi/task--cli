"""Замер времени работы режимов process / analyze / stats."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run_mode(mode: str, extra: list[str], repeat: int = 5) -> float:
    """Запускает main.py в заданном режиме и возвращает среднее время."""
    cmd = [
        sys.executable, str(ROOT / "main.py"),
        "-i", str(ROOT / "data" / "timeseries_large.json"),
        "--mode", mode,
        *extra,
    ]
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        times.append(time.perf_counter() - start)
    return sum(times) / len(times)


def main():
    modes = {
        "process": ["--window", "50", "--output", str(ROOT / "data" / "output_bench.json")],
        "analyze": ["--min-value", "20.0"],
        "stats": ["--window", "50"],
    }
    print(f"{'mode':<10}{'avg time, s':>14}")
    for name, extra in modes.items():
        avg = run_mode(name, extra)
        print(f"{name:<10}{avg:>14.4f}")


if __name__ == "__main__":
    main()