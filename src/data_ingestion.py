import logging
from pathlib import Path
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
REPORT_FILE = Path(__file__).resolve().parent.parent / "reports" / "data_quality_report.md"


def main():
    files = sorted(RAW_DIR.glob("*.csv"))
    if not files:
        logger.warning("No CSV files found")
        return

    profiles = []
    for f in files:
        df = pd.read_csv(f, encoding="utf-8-sig")
        missing = df.isnull().sum()
        profiles.append({
            "name": f.name,
            "shape": df.shape,
            "cols": list(df.columns),
            "dtypes": {c: str(d.dtype) for c, d in df.dtypes.items()},
            "head": df.head(5).to_string(),
            "missing": missing[missing > 0].to_dict(),
            "total_missing": int(missing.sum()),
            "dupes": int(df.duplicated().sum()),
            "cells": int(df.size),
        })
        logger.info("%s: %s rows x %s cols", f.name, *df.shape)

    lines = ["# Data Quality Summary Report", ""]
    lines.append(f"**Generated:** {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"**Files:** {len(profiles)}")
    lines.append("")
    gm, gc, gd = 0, 0, 0
    for p in profiles:
        lines.append(f"---\n## {p['name']}\n")
        lines.append(f"- Shape: {p['shape'][0]} rows x {p['shape'][1]} cols")
        lines.append(f"- Cells: {p['cells']:,} | Missing: {p['total_missing']:,} | Dupes: {p['dupes']:,}")
        lines.append("\n### Columns\n| Column | Type |")
        lines.append("|--------|-----|")
        for c, d in p['dtypes'].items():
            lines.append(f"| {c} | {d} |")
        if p['missing']:
            lines.append("\n### Missing\n| Column | Count |")
            lines.append("|--------|------|")
            for c, v in p['missing'].items():
                lines.append(f"| {c} | {v} |")
        lines.append(f"\n### First 5\n```\n{p['head']}\n```\n")
        gm += p['total_missing']
        gc += p['cells']
        gd += p['dupes']

    lines.append(f"---\n**Total cells:** {gc:,} | **Missing:** {gm:,} | **Dupes:** {gd:,}")
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")
    logger.info("Report saved to %s", REPORT_FILE)


if __name__ == "__main__":
    main()
