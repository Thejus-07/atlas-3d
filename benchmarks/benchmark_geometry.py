"""Performance benchmark for camera geometry."""

from pathlib import Path
from time import perf_counter
from datetime import datetime, timezone

import json
import platform
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

from atlas3d.geometry.camera import CameraIntrinsics

from atlas3d.geometry.projection import (
    project_points,
    backproject_points
)


def measure(function, warmup=3, runs=10):

    for _ in range(warmup):
        function()

    timings = []

    for _ in range(runs):

        start = perf_counter()

        function()

        elapsed = (perf_counter() - start) * 1000

        timings.append(elapsed)

    return {
        "mean_ms": float(np.mean(timings)),
        "median_ms": float(np.median(timings)),
        "p95_ms": float(np.percentile(timings, 95))
    }


def main():

    camera = CameraIntrinsics.from_focal_length(
        1280, 720, 800
    )

    rng = np.random.default_rng(42)

    workloads = [
        1000,
        10000,
        19200,
        76800,
        307200,
        921600
    ]

    results = []

    print("=" * 76)
    print("ATLAS 3D - GEOMETRY PERFORMANCE BENCHMARK")
    print("=" * 76)

    print(
        f"{'Points':>10}"
        f"{'Project ms':>15}"
        f"{'Backproj ms':>15}"
        f"{'Max error':>18}"
    )

    for count in workloads:

        points = rng.uniform(
            low=[-5, -5, 0.5],
            high=[5, 5, 20],
            size=(count, 3)
        )

        pixels = project_points(points, camera)
        depths = points[:, 2]

        projection_stats = measure(
            lambda: project_points(points, camera)
        )

        backprojection_stats = measure(
            lambda: backproject_points(
                pixels, depths, camera
            )
        )

        recovered = backproject_points(
            pixels,
            depths,
            camera
        )

        error = float(
            np.max(
                np.linalg.norm(
                    points - recovered,
                    axis=1
                )
            )
        )

        assert np.allclose(
            points,
            recovered,
            atol=1e-10,
            rtol=0
        )

        results.append({
            "point_count": count,
            "projection": projection_stats,
            "backprojection": backprojection_stats,
            "max_roundtrip_error": error,
            "xyz_memory_bytes": points.nbytes
        })

        print(
            f"{count:>10,}"
            f"{projection_stats['mean_ms']:>15.3f}"
            f"{backprojection_stats['mean_ms']:>15.3f}"
            f"{error:>18.3e}"
        )

    report = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "numpy": np.__version__,
        "seed": 42,
        "warmup_runs": 3,
        "measured_runs": 10,
        "results": results
    }

    output = (
        ROOT / "benchmarks"
        / "geometry_baseline.json"
    )

    output.write_text(
        json.dumps(report, indent=2) + "\n",
        encoding="utf-8"
    )

    print("=" * 76)
    print("[OK] All benchmark round-trip checks passed")
    print("[SAVED]", output.relative_to(ROOT))
    print("=" * 76)


if __name__ == "__main__":
    main()
