import logging
from pathlib import Path
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
REPORT_FILE = Path(__file__).resolve().parent.parent / "reports" / "amfi_validation_report.md"


def main():
    fund = pd.read_csv(RAW_DIR / "01_fund_master.csv")
    nav = pd.read_csv(RAW_DIR / "02_nav_history.csv")

    fcodes = set(fund["amfi_code"].dropna().unique())
    ncodes = set(nav["amfi_code"].dropna().unique())

    missing = fcodes - ncodes
    extra = ncodes - fcodes
    fund_dupes = int(fund["amfi_code"].duplicated().sum())
    nav_dupes = int(nav["amfi_code"].duplicated().sum())

    lines = [
        "# AMFI Validation Report",
        "",
        f"Fund Master: {fund.shape[0]} rows x {fund.shape[1]} cols",
        f"NAV History: {nav.shape[0]} rows x {nav.shape[1]} cols",
        f"Unique codes in fund: {len(fcodes)}, nav: {len(ncodes)}, both: {len(fcodes & ncodes)}",
        "",
        f"Missing in NAV: {len(missing)} | Extra in NAV: {len(extra)}",
        f"Fund dupes: {fund_dupes} | NAV dupes: {nav_dupes}",
        "",
    ]
    if missing:
        lines.append("### Missing codes")
        for c in sorted(missing):
            lines.append(f"- {c}")
    if extra:
        lines.append("### Extra codes")
        for c in sorted(extra):
            lines.append(f"- {c}")

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")
    logger.info("Report saved")


if __name__ == "__main__":
    main()
