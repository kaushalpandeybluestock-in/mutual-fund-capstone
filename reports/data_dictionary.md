# Data Dictionary — Mutual Fund Analytics Capstone

## dim_fund — Fund Master

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| amfi_code | INTEGER | Unique AMFI identifier for each mutual fund scheme | 01_fund_master.csv |
| fund_house | TEXT | Name of the fund house managing the scheme | 01_fund_master.csv |
| scheme_name | TEXT | Full name of the mutual fund scheme | 01_fund_master.csv |
| category | TEXT | Broad fund category (Equity, Debt, Hybrid, etc.) | 01_fund_master.csv |
| sub_category | TEXT | Sub-category within the category (Large Cap, Mid Cap, etc.) | 01_fund_master.csv |
| plan | TEXT | Regular or Direct plan variant | 01_fund_master.csv |
| launch_date | TEXT | Date the scheme was launched | 01_fund_master.csv |
| benchmark | TEXT | Benchmark index the scheme is compared against | 01_fund_master.csv |
| expense_ratio_pct | REAL | Annual expense ratio as percentage of AUM | 01_fund_master.csv |
| exit_load_pct | REAL | Exit load charged on redemptions within lock-in period | 01_fund_master.csv |
| min_sip_amount | INTEGER | Minimum monthly SIP investment amount (INR) | 01_fund_master.csv |
| min_lumpsum_amount | INTEGER | Minimum lump-sum investment amount (INR) | 01_fund_master.csv |
| fund_manager | TEXT | Name of the fund manager | 01_fund_master.csv |
| risk_category | TEXT | Risk level assigned to the scheme (Moderate, High, etc.) | 01_fund_master.csv |
| sebi_category_code | TEXT | SEBI-standardised category code | 01_fund_master.csv |

## dim_date — Date Dimension

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| date | TEXT | Calendar date (YYYY-MM-DD) | Generated from all date columns |
| year | INTEGER | Year extracted from date | Generated |
| month | INTEGER | Month number (1–12) | Generated |
| day | INTEGER | Day of month (1–31) | Generated |
| quarter | INTEGER | Fiscal quarter (1–4) | Generated |
| month_name | TEXT | Full month name (January–December) | Generated |
| year_month | TEXT | Year-month key (YYYY-MM) | Generated |

## fact_nav — NAV History

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| id | INTEGER | Surrogate primary key | Auto-generated |
| amfi_code | INTEGER | AMFI code of the scheme (FK → dim_fund) | 02_nav_history.csv |
| date | TEXT | Trading date (FK → dim_date) | 02_nav_history.csv |
| nav | REAL | Net Asset Value per unit in INR | 02_nav_history.csv |

## fact_transactions — Investor Transactions

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| id | INTEGER | Surrogate primary key | Auto-generated |
| investor_id | TEXT | Anonymised investor identifier | 08_investor_transactions.csv |
| transaction_date | TEXT | Date of transaction (FK → dim_date) | 08_investor_transactions.csv |
| amfi_code | INTEGER | Scheme AMFI code (FK → dim_fund) | 08_investor_transactions.csv |
| transaction_type | TEXT | SIP / Lumpsum / Redemption | 08_investor_transactions.csv |
| amount_inr | INTEGER | Transaction amount in INR | 08_investor_transactions.csv |
| state | TEXT | Investor's state of residence | 08_investor_transactions.csv |
| city | TEXT | Investor's city | 08_investor_transactions.csv |
| city_tier | TEXT | T30 (top 30) or B30 (beyond top 30) classification | 08_investor_transactions.csv |
| age_group | TEXT | Age bracket of investor | 08_investor_transactions.csv |
| gender | TEXT | Gender of investor | 08_investor_transactions.csv |
| annual_income_lakh | REAL | Annual income in lakhs INR | 08_investor_transactions.csv |
| payment_mode | TEXT | Payment method (UPI, Cheque, Mandate, etc.) | 08_investor_transactions.csv |
| kyc_status | TEXT | KYC verification status (Verified / Pending) | 08_investor_transactions.csv |

## fact_performance — Scheme Performance

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| amfi_code | INTEGER | AMFI code (PK + FK → dim_fund) | 07_scheme_performance.csv |
| category | TEXT | Fund category | 07_scheme_performance.csv |
| plan | TEXT | Regular or Direct plan | 07_scheme_performance.csv |
| return_1yr_pct | REAL | 1-year trailing return (%) | 07_scheme_performance.csv |
| return_3yr_pct | REAL | 3-year trailing return (%) | 07_scheme_performance.csv |
| return_5yr_pct | REAL | 5-year trailing return (%) | 07_scheme_performance.csv |
| benchmark_3yr_pct | REAL | 3-year benchmark return (%) | 07_scheme_performance.csv |
| alpha | REAL | Excess return over benchmark (%) | 07_scheme_performance.csv |
| beta | REAL | Systematic risk relative to benchmark | 07_scheme_performance.csv |
| sharpe_ratio | REAL | Risk-adjusted return ratio | 07_scheme_performance.csv |
| sortino_ratio | REAL | Downside risk-adjusted return ratio | 07_scheme_performance.csv |
| std_dev_ann_pct | REAL | Annualised standard deviation (%) | 07_scheme_performance.csv |
| max_drawdown_pct | REAL | Maximum peak-to-trough decline (%) | 07_scheme_performance.csv |
| aum_crore | INTEGER | AUM in crores INR | 07_scheme_performance.csv |
| expense_ratio_pct | REAL | Expense ratio (%) | 07_scheme_performance.csv |
| morningstar_rating | INTEGER | Morningstar rating (1–5) | 07_scheme_performance.csv |
| risk_grade | TEXT | Risk grade (Moderate, High, etc.) | 07_scheme_performance.csv |

## fact_aum — AUM by Fund House

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| id | INTEGER | Surrogate primary key | Auto-generated |
| date | TEXT | Reporting date (FK → dim_date) | 03_aum_by_fund_house.csv |
| fund_house | TEXT | Fund house name | 03_aum_by_fund_house.csv |
| aum_lakh_crore | REAL | AUM in lakh crores INR | 03_aum_by_fund_house.csv |
| aum_crore | REAL | AUM in crores INR | 03_aum_by_fund_house.csv |
| num_schemes | INTEGER | Number of schemes under the fund house | 03_aum_by_fund_house.csv |

## fact_sip — Monthly SIP Inflows

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| month | TEXT | Month (YYYY-MM, PK) | 04_monthly_sip_inflows.csv |
| sip_inflow_crore | INTEGER | Monthly SIP inflow in crores INR | 04_monthly_sip_inflows.csv |
| active_sip_accounts_crore | REAL | Active SIP account count in crores | 04_monthly_sip_inflows.csv |
| new_sip_accounts_lakh | REAL | New SIP accounts opened in lakhs | 04_monthly_sip_inflows.csv |
| sip_aum_lakh_crore | REAL | SIP AUM in lakh crores INR | 04_monthly_sip_inflows.csv |
| yoy_growth_pct | REAL | Year-over-year SIP inflow growth (%) | 04_monthly_sip_inflows.csv |

## fact_category_inflows — Category Inflows

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| id | INTEGER | Surrogate primary key | Auto-generated |
| month | TEXT | Month (YYYY-MM) | 05_category_inflows.csv |
| category | TEXT | Fund category (Large Cap, Mid Cap, etc.) | 05_category_inflows.csv |
| net_inflow_crore | REAL | Net inflow in crores INR | 05_category_inflows.csv |

## fact_folio_counts — Industry Folio Count

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| month | TEXT | Quarter-ending month (PK) | 06_industry_folio_count.csv |
| total_folios_crore | REAL | Total folio count in crores | 06_industry_folio_count.csv |
| equity_folios_crore | REAL | Equity folio count in crores | 06_industry_folio_count.csv |
| debt_folios_crore | REAL | Debt folio count in crores | 06_industry_folio_count.csv |
| hybrid_folios_crore | REAL | Hybrid folio count in crores | 06_industry_folio_count.csv |
| others_folios_crore | REAL | Other folio count in crores | 06_industry_folio_count.csv |

## fact_benchmark — Benchmark Indices

| Column | Data Type | Business Definition | Source |
|--------|-----------|-------------------|--------|
| id | INTEGER | Surrogate primary key | Auto-generated |
| date | TEXT | Trading date (FK → dim_date) | 10_benchmark_indices.csv |
| index_name | TEXT | Name of the benchmark index | 10_benchmark_indices.csv |
| close_value | REAL | Closing value of the index | 10_benchmark_indices.csv |