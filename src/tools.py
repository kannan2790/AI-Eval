"""Deterministic financial ratio tools for the Capital Markets AI Analyst.

All functions are intentionally stateless (no class wrapper) so LLM tool-calling
SDKs such as `google-genai` can inspect signatures and docstrings directly.

Conventions:
- Margin ratios and ROE are returned as percentages (e.g., 65.0 means 65.0%).
- Multiple ratios (debt-to-equity, current ratio) are returned as plain ratios
  (e.g., 0.5 means 0.5x).
- Results are rounded to 4 decimal places.
- All monetary inputs must be in the same currency and scale (e.g., CAD millions).
"""

import math


def _validate_finite_number(value:float,name:str)->float:
    #checks if the number is valid int or float and is a finite number
    if isinstance(value,bool) or not isinstance(value,(int,float)):
        raise TypeError(f"{name} is not a valid value, must be int or float")
    if not math.isfinite(value):
        raise ValueError(f"{name} is not a finite number")
    return float(value) 



def gross_margin(gross_profit: float, revenue: float) -> float:
    """Calculate Gross Margin as a percentage: (gross_profit / revenue) * 100.

    Args:
        gross_profit: Gross profit (may be negative if cost of revenue exceeds revenue).
        revenue: Total revenue. Must be strictly greater than 0.

    Returns:
        Gross margin as a percentage rounded to 4 decimal places (e.g., 65.0 for 65%).

    Raises:
        ValueError: If inputs are non-finite or revenue <= 0.
    """
    gp =_validate_finite_number(gross_profit,"gross_profit")
    rev = _validate_finite_number(revenue,"revenue")
    if rev <= 0:
        raise ValueError(f"{rev} is negative or 0")
    return round((gp/rev)*100,4)

def operating_margin(operating_income: float, revenue: float) -> float:
    """Calculate Operating Margin as a percentage: (operating_income / revenue) * 100.

    Args:
        operating_income: Operating income / EBIT (may be negative for operating losses).
        revenue: Total revenue. Must be strictly greater than 0.

    Returns:
        Operating margin as a percentage rounded to 4 decimal places (e.g., 20.0 for 20%).

    Raises:
        ValueError: If inputs are non-finite or revenue <= 0.
    """
    ebit = _validate_finite_number(operating_income, "operating_income")
    rev = _validate_finite_number(revenue, "revenue")
    if rev <= 0:
        raise ValueError(f"revenue must be > 0, got {rev}.")
    return round((ebit / rev) * 100, 4)


def debt_to_equity(total_debt: float, shareholders_equity: float) -> float:
    """Calculate Debt-to-Equity ratio: total_debt / shareholders_equity.

    Args:
        total_debt: Total short-term and long-term debt. Must be >= 0.
        shareholders_equity: Total shareholders' equity. Must be strictly > 0.

    Returns:
        Debt-to-equity ratio rounded to 4 decimal places (e.g., 0.5 for 0.5x).

    Raises:
        ValueError: If inputs are non-finite, total_debt < 0, or shareholders_equity <= 0.
    """
    debt = _validate_finite_number(total_debt, "total_debt")
    equity = _validate_finite_number(shareholders_equity, "shareholders_equity")
    if debt < 0:
        raise ValueError(f"total_debt must be >= 0, got {debt}.")
    if equity <= 0:
        raise ValueError(f"shareholders_equity must be > 0, got {equity}.")
    return round(debt / equity, 4)


def current_ratio(current_assets: float, current_liabilities: float) -> float:
    """Calculate Current Ratio: current_assets / current_liabilities.

    Args:
        current_assets: Total current assets. Must be >= 0.
        current_liabilities: Total current liabilities. Must be strictly > 0.

    Returns:
        Current ratio rounded to 4 decimal places (e.g., 1.5 for 1.5x).

    Raises:
        ValueError: If inputs are non-finite, current_assets < 0, or current_liabilities <= 0.
    """
    assets = _validate_finite_number(current_assets, "current_assets")
    liabilities = _validate_finite_number(current_liabilities, "current_liabilities")
    if assets < 0:
        raise ValueError(f"current_assets must be >= 0, got {assets}.")
    if liabilities <= 0:
        raise ValueError(f"current_liabilities must be > 0, got {liabilities}.")
    return round(assets / liabilities, 4)


def return_on_equity(net_income: float, shareholders_equity: float) -> float:
    """Calculate Return on Equity (ROE) as a percentage: (net_income / shareholders_equity) * 100.

    Args:
        net_income: Net income (may be negative for a net loss).
        shareholders_equity: Total shareholders' equity. Must be strictly > 0.

    Returns:
        ROE as a percentage rounded to 4 decimal places (e.g., 17.0 for 17%).

    Raises:
        ValueError: If inputs are non-finite or shareholders_equity <= 0.
    """
    ni = _validate_finite_number(net_income, "net_income")
    equity = _validate_finite_number(shareholders_equity, "shareholders_equity")
    if equity <= 0:
        raise ValueError(f"shareholders_equity must be > 0, got {equity}.")
    return round((ni / equity) * 100, 4)
