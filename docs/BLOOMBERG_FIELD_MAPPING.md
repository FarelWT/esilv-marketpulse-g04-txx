# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

- Source: data/sample/bloomberg_reference_sample.json
- Expected canonical reference: data/sample/bloomberg_reference_expected.json
- Reference: labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md (instructor starter repository)
- Live connectivity: not demonstrated

## Market instruments

| Role | Canonical ticker | Bloomberg identifier | Sample observations |
|---|---|---|---|
| Instrument | AAPL | AAPL US Equity | 21, from 2026-09-01 to 2026-09-30 |
| Benchmark | SP500 | SPX Index | 21, from 2026-09-01 to 2026-09-30 |

The canonical tickers stay AAPL and SP500. The Bloomberg identifiers are
used only at the provider boundary and must never reach analytics.py.

## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | observation_date | teaching wrapper key, string "YYYY-MM-DD" |
| ticker | application mapping (canonical_ticker) | AAPL or SP500, never the Bloomberg identifier |
| open | open_value | teaching wrapper key, converted to float |
| high | high_value | teaching wrapper key, converted to float |
| low | low_value | teaching wrapper key, converted to float |
| close | close_value | teaching wrapper key, converted to float |
| volume | volume_value | teaching wrapper key, converted to int; 0 for SPX Index |

The source keys above are teaching wrapper keys from the APPROVED_SAMPLE
fixture. They are not Bloomberg LIVE field mnemonics.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity -> canonical ticker AAPL
- Benchmark identifier: SPX Index -> canonical ticker SP500
- Date representation: string "YYYY-MM-DD" in observation_date
- Input structure: JSON object with a "series" list; each series has role,
  canonical_ticker, provider_identifier and an "observations" list
- Missing fields: none; volume_value is 0 for every SPX Index observation
- Special normalization notes: SPX Index prices are stored as integers in the
  sample (for example 6600) and must be converted with float(); volume with int();
  the ticker comes from canonical_ticker, never from provider_identifier
- Expected canonical reference (APPROVED_SAMPLE only):
  data/sample/bloomberg_reference_expected.json