# Checkpoint B

## Student

- Name: Thomas Dégardin
- GitHub: [@thomasdgn](https://github.com/thomasdgn)

## Contribution

- TD8 guide branch: `docs/lab-8`
- TD8 guide commit: `6b0eeeff3722cd5e0aa0c25172225b651f86172d`
- Merged pull request: [#5 — Add of Lab 8 in repo](https://github.com/Noemie31500/esilv-marketpulse-g04-t08/pull/5)
- Yahoo Finance implementation branch: `feature/yahoo-provider`
- Yahoo Finance implementation commit and pull request: pending
- Reviewed pull request: [#2 — td02 part2](https://github.com/Noemie31500/esilv-marketpulse-g04-t08/pull/2#pullrequestreview-6099588427)

## Work completed

The Yahoo Finance provider fetches one month of daily data for AAPL and the S&P 500. It maps Yahoo's `^GSPC` symbol to the project's `SP500` ticker and converts the results to the same row format used in TD7. MarketPulse compares both series on their shared trading dates and uses the existing analytics to calculate period returns, relative performance, and base-100 values.

## Evidence

- [01_pull_request.png](01_pull_request.png) shows the merged TD8 guide pull request.
- [02_code_review.png](02_code_review.png) shows the review on Noemie's pull request about handling missing CSV prices.
- [03_yahoo_market_data.png](03_yahoo_market_data.png) shows captured output from live Yahoo Finance requests for AAPL and the S&P 500.
- [04_instrument_benchmark.png](04_instrument_benchmark.png) shows the MarketPulse comparison over one month at daily frequency.
