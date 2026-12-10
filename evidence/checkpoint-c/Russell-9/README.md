# Checkpoint C

## Student

- Name: Russell FOLEFACK ZEBAZE
- GitHub: @Russell-9

## Roles held in TD09-TD12

- TD09: Checker - documented the Bloomberg market instruments (5bedb38)
- TD10: Checker + Reviewer - checked provider rows against the expected reference, reviewed PR #18
- TD11: Builder - created src/dashboard.py with context and indicators (58be73a)
- TD12: Integrator - release cleanup (8fe215d), opened and merged PR #20

## Final release

- Final provider / mode: Bloomberg stage - APPROVED_SAMPLE
- Live Bloomberg connectivity: not demonstrated
- Pull Request authored in TD09-TD12: #20 (Feature/final integration)

## Clean run (04_reproducible_run.png)

Fresh clone of main in /tmp/marketpulse-repro, new virtual environment:

    git clone -b main https://github.com/Russell-9/esilv-marketpulse-g04-groupe20.git marketpulse-repro
    cd marketpulse-repro
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python src/main.py

Result: Bloomberg stage - APPROVED_SAMPLE, +6.48%, +2.15%, +4.33 percentage points.

## Main difficulty

Keeping the terminal and the dashboard consistent: both must consume the same
build_market_snapshot() instead of recomputing the analytics.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
