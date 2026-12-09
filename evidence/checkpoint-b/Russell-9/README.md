# Checkpoint B

## Student

- Name: Russell FOLEFACK ZEBAZE
- GitHub: @Russell-9

## Contribution

- TD07 branch: feature/market-comparison
- TD08 role: Integrator on feature/yahoo-provider
- Main commits:
  - 8fd913c feat: add reusable market comparison analytics
  - ee70af8 feat: integrate Yahoo Finance provider in main
- Pull Request: #5
- Reviewed Pull Request: #3

## Work completed

Integrated the TD07 analytics into main.py (normalization, alignment,
period return, base 100, relative performance). In TD08, connected the
Yahoo Finance provider to main.py: AAPL and SP500 (^GSPC at the provider
boundary only) over 1 month, daily, reusing analytics.py unchanged.

## Main difficulty

Keeping SP500 as the canonical ticker while Yahoo uses ^GSPC, and setting
up a Python virtual environment on Ubuntu to install yfinance.

## Evidence

- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png
