# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
Live connectivity: not demonstrated.

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

## Field mapping

| MarketPulse field | Source field | Type |
|---|---|---|
| date | observation_date | str |
| ticker | canonical_ticker | str |
| open | open_value | float |
| high | high_value | float |
| low | low_value | float |
| close | close_value | float |
| volume | volume_value | int |

These are teaching wrapper keys, not Bloomberg LIVE field mnemonics.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity
- Benchmark identifier: SPX Index
- Date representation: YYYY-MM-DD
- Input structure: JSON series containing observations
- Missing fields: verify against the approved sample
- Normalization: preserve AAPL and SP500 canonical tickers
- Convert OHLC values to float and volume to int
- Expected canonical reference:
  data/sample/bloomberg_reference_expected.json
- No live Bloomberg connectivity is claimed.
