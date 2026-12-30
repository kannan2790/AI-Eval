
import re
from pytest import fixture
from src.config import MERIDIAN_10K_PATH


def _extract_millions(text: str, label: str) -> float:
    pattern = rf"-\s+{re.escape(label)}:\s+\$([\d,]+(?:\.\d+)?)M"
    match = re.search(pattern, text)
    if not match:
        raise ValueError(f"Could not find {label!r} in filing.")
    return float(match.group(1).replace(",", ""))


@fixture
def meridian_figures() -> dict[str, float]:
    text = MERIDIAN_10K_PATH.read_text(encoding="utf-8")
    return {
        "revenue": _extract_millions(text, "Total Revenue"),
        "gross_profit": _extract_millions(text, "Gross Profit"),
        "operating_income": _extract_millions(text, "Operating Income (EBIT)"),
        "net_income": _extract_millions(text, "Net Income"),
        "current_assets": _extract_millions(text, "Total Current Assets"),
        "current_liabilities": _extract_millions(text, "Total Current Liabilities"),
        "total_debt": _extract_millions(text, "Total Debt (Short-Term + Long-Term)"),
        "shareholders_equity": _extract_millions(text, "Total Shareholders' Equity"),
    }