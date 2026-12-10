# Checkpoint B

## Student

- Name: Lina ABBES
- GitHub: @abbeslina-create

## Contribution

- TD05 branch: feature/display-market-metadata
- TD07 branch: feature/relative-and-base100
- TD08 role: Checker on feature/yahoo-provider
- Main commits:
  - bfd2625 feat: display market metadata
  - 7d23a59 chore: record yfinance dependency
- Pull Request: #12
- Reviewed Pull Request: #8

## Work completed

Wrote calculate_relative_performance and calculate_base_100 in TD07.
In TD08, installed and recorded yfinance in requirements.txt, validated one
canonical Yahoo row and its types, and reviewed the Yahoo provider PR.
Displayed the instrument currency and markets in the terminal output.

## Main difficulty

Rewriting calculate_base_100 with plain Python lists instead of pandas
(.iloc), so it works on canonical rows.

## Evidence

- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png
