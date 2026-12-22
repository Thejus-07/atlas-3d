"""Performance benchmark for ATLAS 3D preprocessing."""

import json
import platform
import os
import time
from pathlib import Path
from datetime import datetime, timezone

import cv2
import numpy as np

from atlas3d.vision.preprocessing import preprocess_image


RESOLUTIONS = {
    "VGA": (640, 480),
    "HD": (1280, 720),
    "Full HD": (1920, 1080),
    "4K UHD": (3840, 2160)
}

WARMUP_RUNS = 5
BENCHMARK_RUNS = 30


def benchmark_resolution(name, width, height):
    """Measure preprocessing latency at one resolution."""

    rng = np.random.default_rng(42)

    image = rng.integers(
        0, 256,
        size=(height, width, 3),
        dtype=np.uint8
    )

    # Warm up the processing pipeline
    for _ in range(WARMUP_RUNS):
        preprocess_image(image)

    timings = []

    # Measure execution time
    for _ in range(BENCHMARK_RUNS):
        start = time.perf_counter()

        preprocess_image(image)

        end = time.perf_counter()

        timings.append((end - start) * 1000)

    timings = np.array(timings)

    mean_ms = float(np.mean(timings))

    return {
        "resolution": name,
        "width": width,
        "height": height,
        "pixels": width * height,
        "runs": BENCHMARK_RUNS,
        "mean_ms": round(mean_ms, 3),
        "median_ms": round(float(np.median(timings)), 3),
        "min_ms": round(float(np.min(timings)), 3),
        "max_ms": round(float(np.max(timings)), 3),
        "p95_ms": round(float(np.percentile(timings, 95)), 3),
        "estimated_fps": round(1000 / mean_ms, 2)
    }


def main():
    results = []

    print("=" * 65)
    print("ATLAS 3D - PREPROCESSING PERFORMANCE BENCHMARK")
    print("=" * 65)

    print("Warmup runs:", WARMUP_RUNS)
    print("Measured runs:", BENCHMARK_RUNS)
    print("OpenCV threads:", cv2.getNumThreads())

    for name, (width, height) in RESOLUTIONS.items():
        result = benchmark_resolution(name, width, height)

        results.append(result)

        print(f"\n{name} ({width} x {height})")
        print("Mean latency:", result["mean_ms"], "ms")
        print("Median latency:", result["median_ms"], "ms")
        print("P95 latency:", result["p95_ms"], "ms")
        print("Estimated FPS:", result["estimated_fps"])

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "platform": platform.system(),
            "architecture": platform.machine(),
            "python": platform.python_version(),
            "opencv": cv2.__version__,
            "numpy": np.__version__,
            "logical_cpu_cores": os.cpu_count(),
            "opencv_threads": cv2.getNumThreads(),
            "runtime": "Google Colab CPU"
        },
        "parameters": {
            "kernel_size": 5,
            "low_threshold": 50,
            "high_threshold": 150,
            "warmup_runs": WARMUP_RUNS,
            "benchmark_runs": BENCHMARK_RUNS,
            "input_type": "seeded random RGB image",
            "random_seed": 42
        },
        "results": results
    }

    output = (
        Path(__file__).resolve().parent
        / "preprocessing_baseline.json"
    )

    output.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print("\nBenchmark report saved:", output.name)
    print("=" * 65)
    print("BENCHMARK COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
