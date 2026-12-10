import pytest

from analytics import calculate_daily_returns


def test_calculate_daily_returns_known_values():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 99.0},
    ]
    returns = [row["return"] for row in calculate_daily_returns(prices)]
    assert returns == pytest.approx([10.0, -10.0])
