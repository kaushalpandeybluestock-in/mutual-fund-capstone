-- ============================================================
-- Mutual Fund Analytics Capstone — Star Schema
-- SQLite CREATE TABLE statements
-- ============================================================

-- Dimension: Fund master
CREATE TABLE dim_fund (
    amfi_code          INTEGER PRIMARY KEY,
    fund_house         TEXT,
    scheme_name        TEXT,
    category           TEXT,
    sub_category       TEXT,
    plan               TEXT,
    launch_date        TEXT,
    benchmark          TEXT,
    expense_ratio_pct  REAL,
    exit_load_pct      REAL,
    min_sip_amount     INTEGER,
    min_lumpsum_amount INTEGER,
    fund_manager       TEXT,
    risk_category      TEXT,
    sebi_category_code TEXT
);

-- Dimension: Date
CREATE TABLE dim_date (
    date        TEXT PRIMARY KEY,
    year        INTEGER,
    month       INTEGER,
    day         INTEGER,
    quarter     INTEGER,
    month_name  TEXT,
    year_month  TEXT
);

-- Fact: NAV history
CREATE TABLE fact_nav (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code  INTEGER,
    date       TEXT,
    nav        REAL,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code),
    FOREIGN KEY (date) REFERENCES dim_date(date)
);

-- Fact: Investor transactions
CREATE TABLE fact_transactions (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id     TEXT,
    transaction_date TEXT,
    amfi_code       INTEGER,
    transaction_type TEXT,
    amount_inr      INTEGER,
    state           TEXT,
    city            TEXT,
    city_tier       TEXT,
    age_group       TEXT,
    gender          TEXT,
    annual_income_lakh REAL,
    payment_mode    TEXT,
    kyc_status      TEXT,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code),
    FOREIGN KEY (transaction_date) REFERENCES dim_date(date)
);

-- Fact: Scheme performance
CREATE TABLE fact_performance (
    amfi_code        INTEGER PRIMARY KEY,
    category         TEXT,
    plan             TEXT,
    return_1yr_pct   REAL,
    return_3yr_pct   REAL,
    return_5yr_pct   REAL,
    benchmark_3yr_pct REAL,
    alpha            REAL,
    beta             REAL,
    sharpe_ratio     REAL,
    sortino_ratio    REAL,
    std_dev_ann_pct  REAL,
    max_drawdown_pct REAL,
    aum_crore        INTEGER,
    expense_ratio_pct REAL,
    morningstar_rating INTEGER,
    risk_grade       TEXT,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code)
);

-- Fact: AUM by fund house
CREATE TABLE fact_aum (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    date            TEXT,
    fund_house      TEXT,
    aum_lakh_crore  REAL,
    aum_crore       REAL,
    num_schemes     INTEGER,
    FOREIGN KEY (date) REFERENCES dim_date(date)
);

-- Fact: Monthly SIP inflows
CREATE TABLE fact_sip (
    month                 TEXT PRIMARY KEY,
    sip_inflow_crore      INTEGER,
    active_sip_accounts_crore REAL,
    new_sip_accounts_lakh REAL,
    sip_aum_lakh_crore    REAL,
    yoy_growth_pct        REAL
);

-- Fact: Category inflows
CREATE TABLE fact_category_inflows (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    month            TEXT,
    category         TEXT,
    net_inflow_crore REAL
);

-- Fact: Folio counts
CREATE TABLE fact_folio_counts (
    month                 TEXT PRIMARY KEY,
    total_folios_crore    REAL,
    equity_folios_crore   REAL,
    debt_folios_crore     REAL,
    hybrid_folios_crore   REAL,
    others_folios_crore   REAL
);

-- Fact: Benchmark indices
CREATE TABLE fact_benchmark (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    date        TEXT,
    index_name  TEXT,
    close_value REAL,
    FOREIGN KEY (date) REFERENCES dim_date(date)
);