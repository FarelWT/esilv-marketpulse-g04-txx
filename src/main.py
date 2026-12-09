from providers.yahoo_provider import (
    fetch_yahoo_prices,
    YAHOO_SYMBOLS,
)

from analytics import (
    align_series,
    calculate_period_return,
    calculate_base_100,
    calculate_relative_performance,
)


def main():
    instrument_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS["AAPL"],
        canonical_ticker="AAPL",
        period="1mo",
        interval="1d",
    )

    benchmark_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS["SP500"],
        canonical_ticker="SP500",
        period="1mo",
        interval="1d",
    )

    print("=== MarketPulse - TD08 ===")
    print("Provider: Yahoo Finance via yfinance")

    print("\n=== Market configuration ===")
    print("Instrument: AAPL - Apple Inc.")
    print("Benchmark: SP500 - S&P 500")
    print("Period: 1 month")
    print("Interval: Daily")

    print("\n=== Yahoo market data ===")
    print(f"AAPL: {len(instrument_prices)} observations")
    print(f"SP500: {len(benchmark_prices)} observations")
    print(instrument_prices[0])
    print(benchmark_prices[0])

    instrument, benchmark = align_series(
        instrument_prices,
        benchmark_prices,
    )

    assert instrument and benchmark
    assert len(instrument) == len(benchmark)
    assert all(
        i["date"] == b["date"]
        for i, b in zip(instrument, benchmark)
    )

    instrument_return = calculate_period_return(instrument)
    benchmark_return = calculate_period_return(benchmark)

    relative = calculate_relative_performance(
        instrument_return,
        benchmark_return,
    )

    instrument_base = calculate_base_100(instrument)
    benchmark_base = calculate_base_100(benchmark)

    assert instrument_base[0]["value"] == 100
    assert benchmark_base[0]["value"] == 100

    print("\n=== Aligned observations ===")
    print(f"Common dates: {len(instrument)}")
    print(f"Start: {instrument[0]['date']}")
    print(f"End: {instrument[-1]['date']}")

    print("\n=== Performance comparison ===")
    print(f"Instrument return: {instrument_return:.2f}%")
    print(f"Benchmark return: {benchmark_return:.2f}%")
    print(f"Relative performance: {relative:+.2f} percentage points")

    print("\n=== Base 100 ===")
    print(f"AAPL: 100 -> {instrument_base[-1]['value']:.2f}")
    print(f"SP500: 100 -> {benchmark_base[-1]['value']:.2f}")

    print("\n=== TD08 validation successful ===")




from providers.bloomberg_provider import (
    fetch_bloomberg_prices,
    provider_label
)

from analytics import (
    align_series,
    calculate_period_return,
    calculate_relative_performance,
    calculate_base_100
)


def build_market_snapshot():

    instrument = {
        "ticker": "AAPL",
        "name": "Apple Inc."
    }

    benchmark = {
        "ticker": "SP500",
        "name": "S&P 500"
    }

    instrument_prices = fetch_bloomberg_prices("AAPL")
    benchmark_prices = fetch_bloomberg_prices("SP500")

    instrument_prices, benchmark_prices = align_series(
        instrument_prices,
        benchmark_prices
    )

    if not instrument_prices or not benchmark_prices:
        raise ValueError("No common market observations")

    instrument_return = calculate_period_return(
        instrument_prices
    )

    benchmark_return = calculate_period_return(
        benchmark_prices
    )

    return {
        "provider": provider_label(),
        "lookback": "1mo",
        "interval": "1d",
        "instrument": instrument,
        "benchmark": benchmark,
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return,
            benchmark_return
        ),
        "instrument_base_100": calculate_base_100(
            instrument_prices
        ),
        "benchmark_base_100": calculate_base_100(
            benchmark_prices
        )
    }



if __name__ == "__main__":
    main()
