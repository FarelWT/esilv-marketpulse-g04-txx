# MarketPulse Architecture

## Project objective

Compare Apple (AAPL) with the S&P 500 benchmark
using reusable financial analytics.

## Data flow

Provider
    -> Canonical market rows
    -> Date alignment
    -> Financial analytics
    -> Shared market snapshot
    -> Terminal and Dash dashboard

## Modules

| Module | Responsibility |
|---|---|
| src/providers/yahoo_provider.py | Yahoo market data |
| src/providers/bloomberg_provider.py | Bloomberg-stage data |
| src/analytics.py | Provider-neutral financial calculations |
| src/main.py | Shared application snapshot and terminal |
| src/dashboard.py | Financial visualization |
| tests/ | Automated validation |
| scripts/ | Reusable validation commands |

## Canonical market data

date, ticker, open, high, low, close, volume

## Financial calculations

Period return = (last close / first close - 1) * 100

Relative performance = instrument return - benchmark return

Base 100 = current close / first close * 100

## Provider independence

Financial analytics do not depend on Yahoo or Bloomberg.

The dashboard consumes the shared application snapshot.

The APPROVED_SAMPLE mode is not live Bloomberg connectivity.

## Validation

    bash scripts/run_tests.sh

## Evidence

Individual evidence is stored in evidence/checkpoint-b
and evidence/checkpoint-c.
