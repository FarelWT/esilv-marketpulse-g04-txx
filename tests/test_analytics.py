import pytest

from analytics import (
    align_series,
    calculate_average_close,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    index_by_date,
)


def test_index_by_date():
    prices = [
        {"date": "2026-09-01", "close": 100},
        {"date": "2026-09-02", "close": 110},
    ]

    result = index_by_date(prices)

    assert result == {
        "2026-09-01": prices[0],
        "2026-09-02": prices[1],
    }


def test_align_series():
    instrument = [
        {"date": "2026-09-01", "close": 100},
        {"date": "2026-09-02", "close": 110},
    ]

    benchmark = [
        {"date": "2026-09-02", "close": 200},
        {"date": "2026-09-03", "close": 210},
    ]

    result = align_series(instrument, benchmark)

    assert result == ([instrument[1]], [benchmark[0]])


def test_calculate_period_return():
    prices = [
        {"close": 100},
        {"close": 110},
    ]

    result = calculate_period_return(prices)

    assert result == pytest.approx(10.0)


def test_calculate_relative_performance():
    result = calculate_relative_performance(10.0, 4.0)

    assert result == pytest.approx(6.0)


def test_calculate_base_100_single_price():
    prices = [
        {
            "date": "2026-09-01",
            "ticker": "AAPL",
            "close": 250,
        },
    ]

    result = calculate_base_100(prices)

    assert result == [
        {
            "date": "2026-09-01",
            "ticker": "AAPL",
            "value": 100.0,
        },
    ]


def test_calculate_period_return_empty():
    with pytest.raises(IndexError):
        calculate_period_return([])


def test_calculate_base_100_empty():
    with pytest.raises(ValueError):
        calculate_base_100([])


def test_calculate_average_close_known_value():
    prices = [{"close": 10.0}, {"close": 20.0}]
    assert calculate_average_close(prices) == pytest.approx(15.0)
