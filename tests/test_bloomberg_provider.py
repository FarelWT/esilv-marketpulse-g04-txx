import json

import pytest

from providers.bloomberg_provider import fetch_bloomberg_prices, find_reference_series


def test_fetch_bloomberg_prices_matches_expected_reference():
    rows = fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500")
    with open("data/sample/bloomberg_reference_expected.json", encoding="utf-8") as file:
        expected = json.load(file)["rows"]
    assert rows == expected


def test_find_reference_series_unknown_identifier_raises_value_error():
    payload = {"series": []}
    with pytest.raises(ValueError):
        find_reference_series(payload, "MSFT US Equity")
