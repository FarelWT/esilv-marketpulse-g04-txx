#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python -m compileall -q src

for test in tests/test_*.py; do
    echo "===== $test ====="
    python "$test"
done

echo "All MarketPulse validation scripts passed."
