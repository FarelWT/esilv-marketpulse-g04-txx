import pytest

from providers.bloomberg_provider import find_reference_series


def test_find_reference_series_rejects_an_unknown_identifier():
    payload = {"series": [{"provider_identifier": "AAPL US Equity"}]}

    with pytest.raises(ValueError, match="SPX Index"):
        find_reference_series(payload, "SPX Index")
