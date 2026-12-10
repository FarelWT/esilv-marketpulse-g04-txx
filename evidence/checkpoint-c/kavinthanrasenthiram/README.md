# Checkpoint C

## Student

- Name: Kavinthan RASENTHIRAM
- GitHub: @kavinthanrasenthiram

## Contribution

- TD09 role: Integrator on docs/bloomberg-mapping
- TD10 role: Builder on feature/bloomberg-provider
- TD11 role: Checker on feature/dash-dashboard
- TD12 role: Builder on feature/final-integration
- Main commits:
  - be4737f docs: add Bloomberg mapping skeleton with access mode
  - 9313758 docs: add TD10 handoff to Bloomberg mapping
  - 5f90e82 feat: add Bloomberg-stage provider with APPROVED_SAMPLE path
  - 940bcf6 chore: record dash and plotly dependencies
  - c4773ce docs: finalize team README for release
- Pull Request authored: #17 (docs: map Bloomberg stage to MarketPulse)
- Reviewed Pull Request: #19

## Work completed

TD09: as Integrator, created docs/BLOOMBERG_FIELD_MAPPING.md with the
access-mode section (APPROVED_SAMPLE, live connectivity not demonstrated),
wrote the TD10 handoff and opened Pull Request #17.
TD10: wrote src/providers/bloomberg_provider.py: identifier mapping
(AAPL -> AAPL US Equity, SP500 -> SPX Index), APPROVED_SAMPLE loader and
normalization of the teaching wrapper keys to canonical rows.
TD11: recorded dash and plotly in requirements.txt.
TD12: finalized the team README (provider and mode, installation, run
commands, architecture, environment constraints).

## Final provider and mode

Bloomberg stage - APPROVED_SAMPLE (instructor-approved teaching sample).
Live Bloomberg connectivity is not demonstrated.

## Reproducible run

Fresh clone of main in a new folder (C:\Users\rk927\marketpulse-repro),
new virtual environment created with python -m venv .venv. PowerShell
blocks activation scripts on this machine, so the environment's Python
was called directly:

    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe src/main.py
    .venv\Scripts\python.exe src/dashboard.py

The installation succeeded, the terminal run shows the
APPROVED_SAMPLE results and the dashboard starts on
http://127.0.0.1:8050/.

## Main difficulty

Keeping Bloomberg-specific identifiers and wrapper keys inside the
provider, so that analytics.py only ever receives the canonical tickers
AAPL and SP500.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
