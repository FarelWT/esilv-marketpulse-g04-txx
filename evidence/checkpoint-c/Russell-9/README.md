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
- Pull Request authored in TD09-TD12: #20 (chore: prepare MarketPulse final release)

## Main difficulty

Keeping the terminal and the dashboard consistent: both must consume the same
build_market_snapshot() instead of recomputing the analytics.

## Evidence

- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png
