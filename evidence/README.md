# MarketPulse

MarketPulse compares a financial instrument with its market benchmark.
It computes the period return, a base-100 series and the relative performance,
and shows them in the terminal and in a Dash dashboard.

## Instrument and benchmark
- Instrument: AAPL - Apple Inc.
- Benchmark: SP500 - S&P 500
- Period: 1 month
- Interval: Daily

## Data provider
Bloomberg stage - APPROVED_SAMPLE.
The data comes from an instructor-approved teaching sample
(`data/sample/bloomberg_reference_sample.json`).
Live Bloomberg connectivity is not demonstrated.

## Install
```bash
python -m venv .venv
source .venv/Scripts/activate      # Git Bash on Windows (Linux/WSL: source .venv/bin/activate)
python -m pip install -r requirements.txt
```

## Run
```bash
python src/main.py          # terminal summary
python src/dashboard.py     # dashboard on http://127.0.0.1:8050/
```

Stop the dashboard with `Ctrl+C`.

## Environment constraints
- Run every command from the repository root.
- A live Bloomberg connection needs an instructor-approved environment.
  The approved sample does not.

## Architecture
provider -> canonical rows -> `analytics.py` -> `build_market_snapshot()` -> terminal and dashboard.

## Evidence
Checkpoint evidence is stored in `evidence/checkpoint-b/` and `evidence/checkpoint-c/`.