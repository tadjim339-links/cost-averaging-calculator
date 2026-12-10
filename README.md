# Cost Averaging Calculator

A Python library that projects portfolio growth under a **dollar-cost averaging (DCA)** strategy. Given an initial investment, recurring monthly contribution, and expected annual return, it computes future value, total contributions, and yearly balance snapshots.

You can try it interactively at [costaveragingcalculator.com](https://costaveragingcalculator.com) — no install needed, just open the page and run projections.

## Install

```bash
pip install cost-averaging  # or just copy cost_averaging.py into your project
```

## Usage

```python
from cost_averaging import project, required_monthly

# Project a 20-year strategy
result = project(initial=1000, monthly=500, annual_return=0.07, years=20)
print(f"Final value: ${result['final_value']:,.2f}")
print(f"Total contributed: ${result['total_contributed']:,.2f}")
print(f"Total returns: ${result['total_returns']:,.2f}")

# Yearly breakdown
for i, val in enumerate(result["yearly_values"]):
    print(f"  Year {i}: ${val:,.2f}")

# Reverse: how much do I need to save per month to reach $1M in 30 years?
monthly_needed = required_monthly(target=1_000_000, annual_return=0.07, years=30)
print(f"Required monthly contribution: ${monthly_needed:,.2f}")
```

## API

### `project(initial, monthly, annual_return, years)`

Returns a dict with:

| Key | Description |
|---|---|
| `final_value` | Portfolio value at end of period |
| `total_contributed` | Sum of all contributions |
| `total_returns` | `final_value - total_contributed` |
| `yearly_values` | List of balance at end of each year |

### `required_monthly(target, initial, annual_return, years)`

Binary-searches for the monthly contribution that reaches `target` after `years`.

## How It Works

The library models a standard cost-averaging plan:

1. Start with an initial principal (`initial`).
2. Each month, the balance grows by the monthly return rate and then a fixed amount is added (`monthly`).
3. The monthly rate is derived from the annual rate: `(1 + annual_return)^(1/12) - 1`.

If you want to visualize this with charts or try different scenarios, visit [this cost averaging calculator](https://costaveragingcalculator.com) for an interactive tool.

## Running Tests

```bash
python3 -m unittest test_cost_averaging -v
```

## License

MIT
