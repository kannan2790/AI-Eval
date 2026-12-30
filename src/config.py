from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FILINGS_DIR = PROJECT_ROOT / "data" / "sample_filings"
MERIDIAN_10K_PATH = FILINGS_DIR / "meridian_fy2025_10k.md"