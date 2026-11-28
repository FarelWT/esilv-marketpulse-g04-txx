from pathlib import Path
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.yahoo_provider import fetch_yahoo_prices


DATA_DIR = Path("data/sample")
YAHOO_SYMBOLS = {"AAPL": "AAPL", "SP500": "^GSPC"}
PERIOD = "1mo"
INTERVAL = "1d"


def main():
    with (DATA_DIR / "instruments.json").open(encoding="utf-8") as file:
        instruments = json.load(file)

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]
    instrument_ticker = instrument["ticker"]
    benchmark_ticker = benchmark["ticker"]

    instrument_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[instrument_ticker],
        canonical_ticker=instrument_ticker,
        period=PERIOD,
        interval=INTERVAL,
    )
    benchmark_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[benchmark_ticker],
        canonical_ticker=benchmark_ticker,
        period=PERIOD,
        interval=INTERVAL,
    )

    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )
    if not aligned_instrument:
        raise SystemExit("AAPL and SP500 have no common trading dates.")

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative = calculate_relative_performance(instrument_return, benchmark_return)
    instrument_base_100 = calculate_base_100(aligned_instrument)
    benchmark_base_100 = calculate_base_100(aligned_benchmark)

    print("=== MarketPulse ===")
    print("Provider: Yahoo Finance via yfinance")
    print("Period: 1 month")
    print("Interval: Daily")
    print(f"Common trading dates: {len(aligned_instrument)}")
    print()
    print(f"{instrument_ticker} - {instrument['name']}: {instrument_return:+.2f}%")
    print(f"{benchmark_ticker} - {benchmark['name']}: {benchmark_return:+.2f}%")
    print(f"{instrument_ticker} vs {benchmark_ticker}: {relative:+.2f} percentage points")
    print()
    print("Base 100")
    print(
        f"{instrument_ticker}: {instrument_base_100[0]['value']:.2f} -> "
        f"{instrument_base_100[-1]['value']:.2f}"
    )
    print(
        f"{benchmark_ticker}: {benchmark_base_100[0]['value']:.2f} -> "
        f"{benchmark_base_100[-1]['value']:.2f}"
    )


if __name__ == "__main__":
    main()