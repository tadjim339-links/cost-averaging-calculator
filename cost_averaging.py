"""Cost Averaging Calculator - a small library for dollar-cost averaging (DCA) projections.

Given an initial investment, recurring monthly contribution, and expected annual return,
this module computes the future value of the portfolio under the cost-averaging strategy.

Usage:
    from cost_averaging import project

    result = project(initial=1000, monthly=500, annual_return=0.07, years=20)
    print(result["final_value"])
"""

import math
from typing import TypedDict


class ProjectionResult(TypedDict):
    final_value: float
    total_contributed: float
    total_returns: float
    yearly_values: list[float]


def project(
    initial: float = 0,
    monthly: float = 0,
    annual_return: float = 0.07,
    years: int = 20,
) -> ProjectionResult:
    """Project portfolio value under a dollar-cost-averaging strategy.

    Args:
        initial: Starting lump-sum investment.
        monthly: Recurring monthly contribution.
        annual_return: Expected annual return (decimal, e.g. 0.07 for 7%).
        years: Projection horizon in years.

    Returns:
        Dict with final_value, total_contributed, total_returns, and yearly_values.
    """
    monthly_rate = (1 + annual_return) ** (1 / 12) - 1
    balance = initial
    total_contributed = initial
    yearly_values = [balance]

    for year in range(1, years + 1):
        for _ in range(12):
            balance = balance * (1 + monthly_rate) + monthly
            total_contributed += monthly
        yearly_values.append(round(balance, 2))

    return {
        "final_value": round(balance, 2),
        "total_contributed": round(total_contributed, 2),
        "total_returns": round(balance - total_contributed, 2),
        "yearly_values": yearly_values,
    }


def required_monthly(
    target: float,
    initial: float = 0,
    annual_return: float = 0.07,
    years: int = 20,
) -> float:
    """Calculate the monthly contribution needed to reach a target.

    Uses binary search on the monthly contribution.
    """
    lo, hi = 0.0, target / (years * 12)
    for _ in range(200):
        mid = (lo + hi) / 2
        result = project(initial=initial, monthly=mid, annual_return=annual_return, years=years)
        if result["final_value"] < target:
            lo = mid
        else:
            hi = mid
    return round((lo + hi) / 2, 2)
