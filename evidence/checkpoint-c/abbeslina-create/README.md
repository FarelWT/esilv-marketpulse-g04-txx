# Checkpoint C

## Student

- Name: Lina ABBES
- GitHub: @abbeslina-create

## Roles held in TD09-TD12

- TD09: Builder - mapped the Bloomberg sample fields to canonical rows (0551a56)
- TD10: Integrator - build_market_snapshot() and terminal output (c399b97), opened and merged PR #18
- TD11: Integrator - base-100 chart and final dashboard layout (3883b48), opened and merged PR #19
- TD12: Checker + Reviewer - clean reproducibility test of the release branch, reviewed PR #20

## Final release

- Final provider / mode: Bloomberg stage - APPROVED_SAMPLE
- Live Bloomberg connectivity: not demonstrated
- Pull Request authored in TD09-TD12: #18 (Feature/bloomberg provider)

## Clean run (04_reproducible_run.png)

Fresh clone of main in /tmp/marketpulse-repro, in my Codespace, new virtual environment:

    git clone -b main https://github.com/Russell-9/esilv-marketpulse-g04-groupe20.git marketpulse-repro
    cd marketpulse-repro
    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python src/main.py

Result: Bloomberg stage - APPROVED_SAMPLE, +6.48%, +2.15%, +4.33 percentage points.

## Main difficulty

Writing build_market_snapshot() so that it returns exactly the 10 contract keys
and lets both the terminal and the dashboard reuse the same values.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
