# Python Free-Threading Demo

A simple demo showing Python 3.14's free-threading mode (no GIL).

## What is the GIL?

Python's Global Interpreter Lock (GIL) allows only one thread to run at a time. This means threading doesn't speed up CPU-bound tasks. Python 3.13+ offers an experimental free-threading mode that removes this limitation.

## What this demo does

Integrates sin(x) from 0 to π using the trapezoidal rule. The answer is 2.

The work is split across multiple threads. With GIL disabled, threads run in parallel and finish faster.

## Requirements

Python 3.14 with free-threading enabled. Download from [python.org](https://www.python.org/downloads/) and select the free-threaded installer, or use a package manager:

```bash
# Using uv
uv venv --python cpython-3.14.0+freethreaded .venv
source .venv/bin/activate

# Using pyenv
pyenv install 3.14.0t
pyenv virtualenv 3.14.0t free-threading-demo
pyenv activate free-threading-demo

# Using conda
conda create -n free-threading-demo python=3.14 python-freethreading
conda activate free-threading-demo
```

## Run

```bash
python integration_demo.py
```

## Expected output

```
∫sin(x)dx from 0 to π  |  50,000,000 trapezoids  |  10 threads

=== GIL OFF ===
  GIL enabled: False
  Thread 0: 0.048943
  Thread 9: 0.048943
  ...
  Total: 2.000000  |  Time: 1.20s

=== GIL ON ===
  GIL enabled: True
  Thread 0: 0.048943
  ...
  Total: 2.000000  |  Time: 5.60s
```

With GIL OFF, threads run simultaneously. The speedup depends on your CPU core count.

## How it works

```
[0, π] split into N chunks

Thread 0: ∫sin(x) from 0 to π/N
Thread 1: ∫sin(x) from π/N to 2π/N
...
Thread N: ∫sin(x) from (N-1)π/N to π

Final result = sum of all thread results
```

## Control GIL manually

```bash
PYTHON_GIL=0 python integration_demo.py --run  # GIL disabled
PYTHON_GIL=1 python integration_demo.py --run  # GIL enabled
```
