import logging
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
logger = logging.getLogger(__name__)

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
PROC_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"
PROC_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = Path(__file__).resolve().parent.parent / "bluestock_mf.db"


SCHEMA_SQL = """
CREATE TABLE dim_fund (amfi_code INTEGER PRIMARY KEY, fund_house TEXT, scheme_name TEXT, category TEXT, sub_category TEXT, plan TEXT, launch_date TEXT, benchmark TEXT, expense_ratio_pct REAL, exit_load_pct REAL, min_sip_amount INTEGER, min_lumpsum_amount INTEGER, fund_manager TEXT, risk_category TEXT, sebi_category_code TEXT);
CREATE TABLE dim_date (date TEXT PRIMARY KEY, year INTEGER, month INTEGER, day INTEGER, quarter INTEGER, month_name TEXT, year_month TEXT);
CREATE TABLE fact_nav (id INTEGER PRIMARY KEY AUTOINCREMENT, amfi_code INTEGER, date TEXT, nav REAL, FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code), FOREIGN KEY (date) REFERENCES dim_date(date));
CREATE TABLE fact_transactions (id INTEGER PRIMARY KEY AUTOINCREMENT, investor_id TEXT, transaction_date TEXT, amfi_code INTEGER, transaction_type TEXT, amount_inr INTEGER, state TEXT, city TEXT, city_tier TEXT, age_group TEXT, gender TEXT, annual_income_lakh REAL, payment_mode TEXT, kyc_status TEXT, FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code), FOREIGN KEY (transaction_date) REFERENCES dim_date(date));
CREATE TABLE fact_performance (amfi_code INTEGER PRIMARY KEY, category TEXT, plan TEXT, return_1yr_pct REAL, return_3yr_pct REAL, return_5yr_pct REAL, benchmark_3yr_pct REAL, alpha REAL, beta REAL, sharpe_ratio REAL, sortino_ratio REAL, std_dev_ann_pct REAL, max_drawdown_pct REAL, aum_crore INTEGER, expense_ratio_pct REAL, morningstar_rating INTEGER, risk_grade TEXT, FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code));
CREATE TABLE fact_aum (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, fund_house TEXT, aum_lakh_crore REAL, aum_crore REAL, num_schemes INTEGER, FOREIGN KEY (date) REFERENCES dim_date(date));
CREATE TABLE fact_sip (month TEXT PRIMARY KEY, sip_inflow_crore INTEGER, active_sip_accounts_crore REAL, new_sip_accounts_lakh REAL, sip_aum_lakh_crore REAL, yoy_growth_pct REAL);
CREATE TABLE fact_category_inflows (id INTEGER PRIMARY KEY AUTOINCREMENT, month TEXT, category TEXT, net_inflow_crore REAL);
CREATE TABLE fact_folio_counts (month TEXT PRIMARY KEY, total_folios_crore REAL, equity_folios_crore REAL, debt_folios_crore REAL, hybrid_folios_crore REAL, others_folios_crore REAL);
CREATE TABLE fact_benchmark (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, index_name TEXT, close_value REAL, FOREIGN KEY (date) REFERENCES dim_date(date));
"""


def main():
    nav = pd.read_csv(RAW_DIR / "02_nav_history.csv")
    nav["date"] = pd.to_datetime(nav["date"])
    nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
    nav = nav.drop_duplicates(subset=["amfi_code", "date"]).sort_values(["amfi_code", "date"]).reset_index(drop=True)
    nav["nav"] = nav.groupby("amfi_code")["nav"].transform(lambda s: s.ffill()).dropna()
    nav.to_csv(PROC_DIR / "02_nav_history_clean.csv", index=False)

    txn = pd.read_csv(RAW_DIR / "08_investor_transactions.csv")
    txn["transaction_type"] = txn["transaction_type"].str.strip().str.title()
    txn = txn[txn["amount_inr"] > 0].copy()
    txn["transaction_date"] = pd.to_datetime(txn["transaction_date"], errors="coerce")
    txn = txn.dropna(subset=["transaction_date"])
    txn["kyc_status"] = txn["kyc_status"].str.strip().str.title()
    txn = txn[txn["kyc_status"].isin(["Verified", "Pending"])].copy()
    txn.to_csv(PROC_DIR / "08_investor_transactions_clean.csv", index=False)

    perf = pd.read_csv(RAW_DIR / "07_scheme_performance.csv")
    for c in ["return_1yr_pct", "return_3yr_pct", "return_5yr_pct"]:
        perf[c] = pd.to_numeric(perf[c], errors="coerce")
    perf = perf[(perf["expense_ratio_pct"] >= 0.1) & (perf["expense_ratio_pct"] <= 2.5)].copy()
    perf.to_csv(PROC_DIR / "07_scheme_performance_clean.csv", index=False)
    logger.info("Cleaning done")

    if DB_PATH.exists():
        DB_PATH.unlink()
    engine = create_engine(f"sqlite:///{DB_PATH}")
    with engine.connect() as conn:
        for s in SCHEMA_SQL.split(";"):
            if s.strip():
                conn.execute(text(s.strip()))
        conn.commit()

    fund = pd.read_csv(RAW_DIR / "01_fund_master.csv")
    aum = pd.read_csv(RAW_DIR / "03_aum_by_fund_house.csv")
    sip = pd.read_csv(RAW_DIR / "04_monthly_sip_inflows.csv")
    cat = pd.read_csv(RAW_DIR / "05_category_inflows.csv")
    folio = pd.read_csv(RAW_DIR / "06_industry_folio_count.csv")
    bench = pd.read_csv(RAW_DIR / "10_benchmark_indices.csv")

    all_dates = pd.concat([
        nav["date"],
        txn["transaction_date"],
        pd.to_datetime(aum["date"], errors="coerce"),
        pd.to_datetime(bench["date"], errors="coerce"),
    ]).dropna().unique()
    dim_date = pd.DataFrame({"date": sorted(all_dates)})
    dim_date["date"] = dim_date["date"].astype(str)
    d = pd.to_datetime(dim_date["date"])
    dim_date["year"] = d.dt.year
    dim_date["month"] = d.dt.month
    dim_date["day"] = d.dt.day
    dim_date["quarter"] = d.dt.quarter
    dim_date["month_name"] = d.dt.month_name()
    dim_date["year_month"] = d.dt.strftime("%Y-%m")

    perf_cols = ["amfi_code", "category", "plan", "return_1yr_pct", "return_3yr_pct",
                 "return_5yr_pct", "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio",
                 "sortino_ratio", "std_dev_ann_pct", "max_drawdown_pct", "aum_crore",
                 "expense_ratio_pct", "morningstar_rating", "risk_grade"]
    perf = perf[[c for c in perf_cols if c in perf.columns]]
    nav["date"] = nav["date"].astype(str)
    txn["transaction_date"] = txn["transaction_date"].astype(str)
    aum["date"] = pd.to_datetime(aum["date"]).astype(str)
    bench["date"] = pd.to_datetime(bench["date"]).astype(str)

    tables = {
        "dim_fund": fund, "dim_date": dim_date, "fact_nav": nav,
        "fact_transactions": txn, "fact_performance": perf, "fact_aum": aum,
        "fact_sip": sip, "fact_category_inflows": cat, "fact_folio_counts": folio,
        "fact_benchmark": bench,
    }
    with engine.begin() as conn:
        for name, df in tables.items():
            df.to_sql(name, conn, if_exists="append", index=False)
            logger.info("Loaded %s rows into %s", len(df), name)

    logger.info("Database: %s", DB_PATH.resolve())


if __name__ == "__main__":
    main()
