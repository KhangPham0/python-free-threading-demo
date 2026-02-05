"""
Numerical Integration Demo: ∫sin(x)dx from 0 to π = 2
Demonstrates Python 3.14 free-threading (no GIL).
"""

import sys, os, time, math, threading, subprocess

NUM_TRAPEZOIDS = 50_000_000


def integrate(start: float, end: float, steps: int) -> float:
    """Integrate sin(x) using trapezoidal rule."""
    h = (end - start) / steps
    total = 0.0
    x = start
    for _ in range(steps):
        total += (math.sin(x) + math.sin(x + h)) / 2 * h
        x += h
    return total


def run_threaded(n_threads: int, verbose: bool = False) -> float:
    """Split [0, π] into n_threads chunks, integrate each in parallel."""
    results = [0.0] * n_threads
    steps_per_thread = NUM_TRAPEZOIDS // n_threads
    width = math.pi / n_threads

    def worker(i):
        results[i] = integrate(i * width, (i + 1) * width, steps_per_thread)
        if verbose:
            print(f"  Thread {i}: {results[i]:.6f}", flush=True)

    # Create threads
    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n_threads)]

    # Start all threads
    for t in threads:
        t.start()

    # Wait for all threads to finish
    for t in threads:
        t.join()

    return sum(results)


if __name__ == "__main__":
    n = os.cpu_count() or 4

    if "--run" in sys.argv:
        # Subprocess: run benchmark and print result
        gil_status = sys._is_gil_enabled() if hasattr(sys, "_is_gil_enabled") else "always on (Python < 3.13)"
        print(f"  GIL enabled: {gil_status}", flush=True)
        start = time.perf_counter()
        result = run_threaded(n, verbose=True)
        elapsed = time.perf_counter() - start
        print(f"  Total: {result:.6f}  |  Time: {elapsed:.2f}s", flush=True)
    else:
        # Main: spawn subprocesses with GIL on/off
        print(f"∫sin(x)dx from 0 to π  |  {NUM_TRAPEZOIDS:,} trapezoids  |  {n} threads\n", flush=True)

        for gil, label in [("0", "GIL OFF"), ("1", "GIL ON")]:
            print(f"=== {label} ===", flush=True)
            env = os.environ | {"PYTHON_GIL": gil}
            subprocess.run([sys.executable, __file__, "--run"], env=env)
            print(flush=True)
