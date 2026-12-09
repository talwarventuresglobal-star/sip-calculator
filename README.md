# Nivesh Core SIP & Withdrawal Calculator

A small, dependency-free Python toolkit for transparent investment-value illustrations: SIP, lump-sum growth, CAGR and month-by-month SWP projections.

> **Educational calculator only.** Outputs are mathematical illustrations based on user-entered assumptions, not investment recommendations, forecasts, or guaranteed returns. Actual outcomes vary. Taxes, fees, exit loads, inflation and market volatility are not modelled.

## Features

- Monthly SIP future-value illustration (contributions assumed at month-end).
- Lump-sum future-value illustration.
- CAGR from starting and ending values.
- SWP schedule with monthly compounding and month-end withdrawals.
- Input validation and automated tests.

## Quick start

Requires Python 3.10+.

\`\`\`bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
\`\`\`

## Example

\`\`\`python
from niveshcore_calculator import sip_future_value, lumpsum_future_value, cagr

print(sip_future_value(monthly_amount=5000, annual_return=0.10, years=10))
print(lumpsum_future_value(principal=100000, annual_return=0.10, years=10))
print(cagr(start_value=100000, end_value=200000, years=5))
\`\`\`

## Calculation conventions

- Annual rates are entered as decimals: \`0.10\` means 10% per year.
- Annual returns are converted to a nominal monthly rate (\`annual_return / 12\`) for SIP and lump-sum illustrations.
- SWP uses an effective monthly rate derived from the annual rate; withdrawal occurs at month-end.
- Monetary values are returned as floats and rounded only for display.

## Scope and limitations

This project does not provide live market data, tax computation, product ranking, suitability assessment, or return prediction. It is not a substitute for client-specific review or required disclosures. Review the assumptions before using or sharing any illustration.

## License

MIT. See [LICENSE](LICENSE).