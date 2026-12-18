"""Профилирование только проектных функций (main.py и src/)."""
import cProfile
import io
import pstats
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import build_parser, run
from src.timeseries import setup_logging

PROJECT_PREFIXES = (str(ROOT / "main.py"), str(ROOT / "src"))


def main():
    parser = build_parser()
    args = parser.parse_args()
    setup_logging(verbose=args.verbose)

    run(args)  # прогрев импортов

    profiler = cProfile.Profile()
    profiler.enable()
    run(args)
    profiler.disable()

    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream)

    entries = []
    for func, (cc, nc, tt, ct, _) in stats.stats.items():
        filename, lineno, name = func
        if filename and any(filename.startswith(p) for p in PROJECT_PREFIXES):
            entries.append((f"{Path(filename).name}:{lineno}({name})", nc, tt, ct))

    entries.sort(key=lambda x: x[3], reverse=True)
    print("Топ функций проекта по cumtime:")
    print(f"{'function':<45}{'ncalls':>8}{'tottime':>10}{'cumtime':>10}")
    for name, nc, tt, ct in entries[:10]:
        print(f"{name:<45}{nc:>8}{tt:>10.6f}{ct:>10.6f}")

    #print("\nВывод pstats по src/:")
    #stats.sort_stats("tottime").print_stats(str(ROOT / "src"))
    print(stream.getvalue())


if __name__ == "__main__":
    main()