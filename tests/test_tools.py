from math import nan

import pytest
from src import tools



def test_ratios_from_meridian_filing(meridian_figures):
    f = meridian_figures
    assert tools.gross_margin(f["gross_profit"], f["revenue"]) == pytest.approx(65.0)
    assert tools.operating_margin(f["operating_income"], f["revenue"]) == pytest.approx(20.0)
    assert tools.debt_to_equity(f["total_debt"], f["shareholders_equity"]) == pytest.approx(0.5)
    assert tools.current_ratio(f["current_assets"], f["current_liabilities"]) == pytest.approx(1.5)
    assert tools.return_on_equity(f["net_income"], f["shareholders_equity"]) == pytest.approx(17.0)

@pytest.mark.parametrize(
    "gross_profit,revenue,expected",
    [(2730, 4200, 65.0), (500, 1000, 50.0), (-100, 1000, -10.0)],
    ids=["meridian_fy2025", "half_margin", "negative_gross_profit"],
)
def test_gross_margin(gross_profit, revenue, expected):
    assert tools.gross_margin(gross_profit, revenue) == pytest.approx(expected)


@pytest.mark.parametrize(
    "operating_income,revenue,expected",
    [(840, 4200, 20.0), (-210, 4200, -5.0)],
    ids=["meridian_fy2025", "operating_loss"],
)
def test_operating_margin(operating_income, revenue, expected):
    assert tools.operating_margin(operating_income, revenue) == pytest.approx(expected)



@pytest.mark.parametrize(
    "total_debt,shareholders_equity,expected",
    [(1800, 3600, 0.5), (0, 3600, 0.0)],
    ids=["meridian_fy2025", "zero_debt"],
)
def test_debt_to_equity(total_debt, shareholders_equity, expected):
    assert tools.debt_to_equity(total_debt, shareholders_equity) == pytest.approx(expected)


@pytest.mark.parametrize(
    "current_assets,current_liabilities,expected",
    [(2160, 1440, 1.5), (0, 1000, 0.0)],
    ids=["meridian_fy2025", "zero_current_assets"],
)
def test_current_ratio(current_assets, current_liabilities, expected):
    assert tools.current_ratio(current_assets, current_liabilities) == pytest.approx(expected)


@pytest.mark.parametrize(
    "net_income,shareholders_equity,expected",
    [(612, 3600, 17.0), (-360, 3600, -10.0), (0, 3600, 0.0)],
    ids=["meridian_fy2025", "net_loss", "breakeven"],
)
def test_return_on_equity(net_income, shareholders_equity, expected):
    assert tools.return_on_equity(net_income, shareholders_equity) == pytest.approx(expected)


@pytest.mark.parametrize("gross_profit,revenue,expected",[(2730, -500.0, 65.0),(800,0,0)],ids=["negative revenue","zero_revenue"])
def test_negative_gross_margin(gross_profit, revenue, expected):
    with pytest.raises(ValueError, match=f"{revenue} is negative or 0"):
        tools.gross_margin(gross_profit,revenue)

@pytest.mark.parametrize("operating_income,revenue,expected",[(840,-200.0,0),(400,0,0)],ids=["negative revenue","zero revenue"])
def test_negative_operating_margin(operating_income,revenue,expected):
    with pytest.raises(ValueError,match=f"revenue must be > 0, got {revenue}."):
        tools.operating_margin(operating_income,revenue)        

@pytest.mark.parametrize("total_debt,shareholders_equity,expected",[(-100.0, 3600, 0.5), (-0.01, 3600, 0.0)],
    ids=["negative_debt", "negative_dept"],
)
def test_negative_debt_to_equity(total_debt, shareholders_equity, expected):
    with pytest.raises(ValueError,match=(f"total_debt must be >= 0, got {total_debt}.")):
        tools.debt_to_equity(total_debt,shareholders_equity)     

@pytest.mark.parametrize("total_debt,shareholders_equity",[(100.0, 0), (10, -10)],
    ids=["zero_shareholder_equity", "negative_shareholder_equity"],
)
def test_negative_debdt_to_shareholderequity(total_debt, shareholders_equity):
    with pytest.raises(ValueError,match=(f"shareholders_equity must be > 0, got {shareholders_equity}.")):
        tools.debt_to_equity(total_debt,shareholders_equity)


@pytest.mark.parametrize("current_assets,current_liabilities",[(-200,10),(-10,40)])
def test_negative_current_assets(current_assets,current_liabilities):
    with pytest.raises(ValueError,match=(f"current_assets must be >= 0, got {current_assets}.")):
        tools.current_ratio(current_assets,current_liabilities)

@pytest.mark.parametrize("current_assets,current_liabilities",[(200,-10),(10,-540),(200,0)])
def test_negative_current_liabilities(current_assets,current_liabilities):
    with pytest.raises(ValueError,match=(f"current_liabilities must be > 0, got {current_liabilities}.")):
        tools.current_ratio(current_assets,current_liabilities)      

@pytest.mark.parametrize(
    "net_income,shareholders_equity",
    [(200, -10), (10, -40.0), (200, 0)],
    ids=["negative_equity_int", "negative_equity_float", "zero_equity"],
)
def test_negative_return_on_equity(net_income, shareholders_equity):
    with pytest.raises(ValueError, match="shareholders_equity must be > 0"):
        tools.return_on_equity(net_income, shareholders_equity)


ALL_RATIO_FUNCS = [
    tools.gross_margin,
    tools.operating_margin,
    tools.debt_to_equity,
    tools.current_ratio,
    tools.return_on_equity,
]


@pytest.mark.parametrize("func", ALL_RATIO_FUNCS)
@pytest.mark.parametrize(
    "arg1, arg2",
    [
        (True, 100),
        (100, False),
        ("100", 100),
        (100, "100"),
    ],
    ids=["bool_arg1", "bool_arg2", "str_arg1", "str_arg2"],
)
def test_non_supported_data_types(func, arg1, arg2):
    with pytest.raises(TypeError, match="not a valid value"):
        func(arg1, arg2)


@pytest.mark.parametrize("func", ALL_RATIO_FUNCS)
@pytest.mark.parametrize(
    "arg1, arg2",
    [
        (nan, 100),
        (100, nan),
        (float("inf"), 100),
        (100, float("inf")),
        (float("-inf"), 100),
        (100, float("-inf")),
    ],
    ids=["nan_arg1", "nan_arg2", "inf_arg1", "inf_arg2", "neg_inf_arg1", "neg_inf_arg2"],
)
def test_non_finite_values(func, arg1, arg2):
    with pytest.raises(ValueError, match="is not a finite number"):
        func(arg1, arg2)


@pytest.mark.parametrize(
    "func, expected",
    [
        (tools.gross_margin, 33.3333),
        (tools.operating_margin, 33.3333),
        (tools.debt_to_equity, 0.3333),
        (tools.current_ratio, 0.3333),
        (tools.return_on_equity, 33.3333),
    ],
    ids=["gross_margin", "operating_margin", "debt_to_equity", "current_ratio", "return_on_equity"],
)
def test_rounding_to_four_decimals(func, expected):
    assert func(1, 3) == expected