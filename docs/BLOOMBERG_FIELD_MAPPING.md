# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Live connectivity: not demonstrated

## Market instruments


| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |
## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | observation_date | String, YYYY-MM-DD |
| ticker | Application mapping | AAPL or SP500 |
| open | open_value | Convert to float |
| high | high_value | Convert to float |
| low | low_value | Convert to float |
| close | close_value | Convert to float |
| volume | volume_value | Convert to int |

The source fields are teaching wrapper keys from the
approved sample, not Bloomberg LIVE field mnemonics.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity
- Benchmark identifier: SPX Index
- Date representation: YYYY-MM-DD
- Input structure: JSON file containing a list of series.
  Each series contains a provider_identifier,
  a canonical_ticker and a list of observations.
- Missing fields: None.
- Special normalization notes:
  - Preserve canonical tickers AAPL and SP500.
  - Convert open, high, low and close to float.
  - Convert volume to int.
  - Preserve SP500 volume values equal to 0.
  - Use the approved sample wrapper keys.
  - Keep analytics.py provider-neutral.
- Data provenance: Illustrative teaching values reused
  from data/sample/prices.csv.
- Expected canonical reference:
  data/sample/bloomberg_reference_expected.json
- Live connectivity: not demonstrated.ta