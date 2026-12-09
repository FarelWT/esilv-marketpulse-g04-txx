# MarketPulse Reproducibility

## Environment

Python and Git are required.

## Installation

Create an isolated Python environment:

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Validation

    bash scripts/run_tests.sh

## Terminal application

    python src/main.py

## Dashboard

    python src/dashboard.py

Open port 8050 in the browser.

## Provider transparency

Yahoo Finance requires external connectivity.

Bloomberg APPROVED_SAMPLE is a teaching fixture,
not evidence of live Bloomberg access.

## Expected architecture

Provider -> Canonical rows -> Analytics
-> Shared snapshot -> Terminal and Dashboard

## Troubleshooting

- Missing package: install requirements.txt.
- Missing common dates: inspect provider observations.
- Dashboard unavailable: check forwarded port 8050.
- External provider outage: report the actual failure.
