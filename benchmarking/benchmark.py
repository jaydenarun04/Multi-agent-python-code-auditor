import os
import sys
import time

# Allow benchmark.py to import from project root
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from orch import orchestrate
from utils.json_handler import save_json


def benchmark():
    files = [
        "sample_code/good.py",
        "sample_code/medium.py",
        "sample_code/bad.py",
    ]

    timings = []

    os.makedirs("results", exist_ok=True)

    for file in files:
        print(f"\nAuditing {file}")

        start = time.perf_counter()

        report = orchestrate(file)

        end = time.perf_counter()

        elapsed = round(end - start, 2)
        timings.append((os.path.basename(file), elapsed))

        filename = os.path.basename(file).replace(".py", "_report.json")
        save_json(report, os.path.join("results", filename))

        print(f"✓ Completed in {elapsed} seconds")

    print("\n==============================")
    print("      BENCHMARK RESULTS")
    print("==============================")

    for name, t in timings:
        print(f"{name:<15} {t:.2f} sec")


if __name__ == "__main__":
    benchmark()
    