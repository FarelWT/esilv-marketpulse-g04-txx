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
- Access mode:
- Instrument identifier:
- Benchmark identifier:
- Date representation:
- Input structure:
- Missing fields:
- Special normalization notes:
- Expected canonical reference (APPROVED_SAMPLE only):
data/sample/bloomberg_reference_expected.json
