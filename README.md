# MarketPulse - Team g04-t20

MarketPulse compares one instrument with its benchmark over the same period and
frequency, then shows the same result in the terminal and in a Dash dashboard.

## Team

| Full name | GitHub username |
|---|---|
| Russell FOLEFACK ZEBAZE | @Russell-9 |
| Kavinthan RASENTHIRAM | @kavinthanrasenthiram |
| Lina ABBES | @abbeslina-create |

## Market comparison

- Instrument: AAPL - Apple Inc.
- Benchmark: SP500 - S&P 500
- Lookback: 1 month
- Interval: Daily

## Provider and mode

Final provider: **Bloomberg stage - APPROVED_SAMPLE**

- Data: `data/sample/bloomberg_reference_sample.json` (instructor-approved teaching fixture)
- Live Bloomberg connectivity is **not** demonstrated.
- The Yahoo Finance provider (`src/providers/yahoo_provider.py`, TD08) is kept in the repository and needs internet access.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate      # Linux, macOS, WSL
# .venv\Scripts\activate       # Windows PowerShell
python -m pip install -r requirements.txt
```

## Run

From the repository root:

```bash
python src/main.py          # terminal output
python src/dashboard.py     # dashboard on http://127.0.0.1:8050 (stop with Ctrl+C)
```

With the approved sample, the terminal shows: AAPL +6.48%, SP500 +2.15%,
relative performance +4.33 percentage points.

## Architecture

```text
src/providers/   provider-specific acquisition -> canonical rows
src/analytics.py alignment, period return, base 100, relative performance
src/main.py      build_market_snapshot() + terminal output
src/dashboard.py Dash presentation of the same snapshot
```

## Environment constraints

- Python 3. On Ubuntu, creating `.venv` may require the `python3-venv` package.
- Bloomberg LIVE only works in the instructor-approved Bloomberg environment.
- In GitHub Codespaces, open the forwarded port 8050 to view the dashboard.

## Continuous integration

- `.github/workflows/ci.yml` runs on every push and pull request: `lint` (ruff check,
  ruff format --check), then `test` (pytest), only if lint is green.
- `.github/workflows/release.yml` runs on every merge into `main`: it reuses the CI,
  then `scripts/next_version.sh` computes the next SemVer tag from the Conventional
  Commits (`feat:` -> MINOR, `fix:` -> PATCH, `!` -> MAJOR, others -> no tag).
- `main` is protected: a pull request with green `lint` and `test` is required.

Run the checks locally:

```bash
ruff check .
ruff format --check .
pytest -q
```

## Evidence

Individual checkpoint evidence is stored in `evidence/checkpoint-a/`,
`evidence/checkpoint-b/` and `evidence/checkpoint-c/`, one folder per GitHub username.

---

Course: MESIFI472326 - Python, Git, Linux · ESILV A4