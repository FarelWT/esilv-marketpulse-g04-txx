import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def row(date, close, ticker="AAPL"):
    return {"date": date, "ticker": ticker, "close": close}


def test_calculate_period_return_nominal():
    prices = [row("2026-09-01", 100.0), row("2026-09-02", 110.0)]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_period_return_known_value():
    prices = [row("2026-09-01", 250.0), row("2026-09-30", 266.20)]
    assert calculate_period_return(prices) == pytest.approx(6.48)


def test_calculate_relative_performance_is_instrument_minus_benchmark():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_base_100_single_element_starts_at_100():
    result = calculate_base_100([row("2026-09-01", 250.0)])
    assert result == [{"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}]


def test_align_series_without_common_dates_returns_empty_lists():
    instrument = [row("2026-09-01", 250.0)]
    benchmark = [row("2026-09-02", 6600.0, "SP500")]
    assert align_series(instrument, benchmark) == ([], [])


def test_calculate_period_return_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        calculate_period_return([])
