import pytest

from analytics import align_series, calculate_daily_returns, calculate_period_return


def test_align_series_keeps_only_shared_dates_in_order():
    aapl = [
        {"date": "2026-01-07", "close": 105},
        {"date": "2026-01-05", "close": 100},
        {"date": "2026-01-06", "close": 104},
    ]
    sp500 = [
        {"date": "2026-01-07", "close": 202},
        {"date": "2026-01-06", "close": 200},
    ]

    assert align_series(aapl, sp500) == ([aapl[2], aapl[0]], [sp500[1], sp500[0]])


def test_calculate_period_return_matches_known_percentage():
    prices = [{"close": 100}, {"close": 95}, {"close": 108}]

    assert calculate_period_return(prices) == pytest.approx(8.0)


def test_calculate_daily_returns_with_one_observation_is_empty():
    prices = [{"date": "2026-01-05", "ticker": "AAPL", "close": 100}]

    assert calculate_daily_returns(prices) == []
