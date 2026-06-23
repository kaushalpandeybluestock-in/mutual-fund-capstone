import logging
from pathlib import Path
import pandas as pd
import requests

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

API = "https://api.mfapi.in/mf"
NAV_DIR = Path(__file__).resolve().parent.parent / "data" / "raw" / "nav_data"
CODES = [119551, 120503, 118632, 119092, 120841]


def main():
    NAV_DIR.mkdir(parents=True, exist_ok=True)
    for code in CODES:
        try:
            resp = requests.get(f"{API}/{code}", timeout=30)
            records = resp.json().get("data", [])
            if not records:
                continue
            df = pd.DataFrame(records)
            df.columns = [c.strip().lower() for c in df.columns]
            df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
            df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
            df.insert(0, "amfi_code", code)
            df.to_csv(NAV_DIR / f"{code}.csv", index=False)
            logger.info("Saved %s — %s records", code, len(df))
        except Exception as e:
            logger.error("Failed %s: %s", code, e)


if __name__ == "__main__":
    main()
