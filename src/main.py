
from pathlib import Path
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)

from providers.bloomberg_provider import (
    fetch_bloomberg_prices,
    provider_label,
)

DATA_DIR = Path("data/sample")
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with (DATA_DIR / "instruments.json").open(encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot():

    instruments = load_instruments()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_bloomberg_prices(instrument["ticker"])
    benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"])

    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )

    if not aligned_instrument:
        raise ValueError("AAPL and SP500 have no common trading dates.")

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)

    return {
        "provider": provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return, benchmark_return
        ),
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def main():

    snapshot = build_market_snapshot()

    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print(f"Provider: {snapshot['provider']}")
    print(f"Period: {snapshot['lookback']}")
    print(f"Interval: {snapshot['interval']}")

    print()
    print(f"Instrument: {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark: {benchmark['ticker']} - {benchmark['name']}")

    print()
    print(f"Instrument return: {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return: {snapshot['benchmark_return']:+.2f}%")

    print()
    print("Relative performance")
    print(
        f"{instrument['ticker']} vs {benchmark['ticker']}: "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )


if __name__ == "__main__":
    main()
