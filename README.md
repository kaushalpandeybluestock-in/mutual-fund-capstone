# Mutual Fund Analytics Capstone

End-to-end data engineering pipeline for Mutual Fund analytics — data ingestion, quality validation, live NAV fetching, and cross-dataset consistency checks.

## Folder Structure

```
mutual-fund-capstone/
├── data/
│   ├── raw/                  # Source CSV files (10 datasets)
│   │   └── nav_data/         # Live NAV fetch outputs
│   └── processed/            # Processed / cleaned datasets
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 02_nav_analysis.ipynb
├── sql/                      # SQL scripts (future)
├── dashboard/                # Dashboard assets (future)
├── reports/
│   ├── data_quality_report.md
│   └── amfi_validation_report.md
├── src/
│   ├── data_ingestion.py     # CSV loader + data quality profiling
│   ├── live_nav_fetch.py     # Live NAV API fetcher
│   └── amfi_validation.py    # AMFI code cross-validation
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. **Clone the repository:**

   ```bash
   git clone <repo-url>
   cd mutual-fund-capstone
   ```

2. **Create a virtual environment (Windows):**

   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Create a virtual environment (macOS / Linux):**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

## How to Run

### Data Ingestion & Quality Report

```bash
python src/data_ingestion.py
```

Generates `reports/data_quality_report.md`.

### Live NAV Fetch

```bash
python src/live_nav_fetch.py
```

Fetches NAV data for 5 bluechip schemes and saves CSVs to `data/raw/nav_data/`.

### AMFI Validation

```bash
python src/amfi_validation.py
```

Cross-validates AMFI codes between `fund_master.csv` and `nav_history.csv`, generates `reports/amfi_validation_report.md`.

### Jupyter Notebooks

```bash
jupyter notebook
```

Open `notebooks/01_data_exploration.ipynb` and `notebooks/02_nav_analysis.ipynb`.

## Datasets

| File | Description |
|------|-------------|
| `01_fund_master.csv` | Scheme master with AMFI code, fund house, category, launch date, expense ratio |
| `02_nav_history.csv` | Daily NAV time-series for all schemes |
| `03_aum_by_fund_house.csv` | Monthly AUM by fund house |
| `04_monthly_sip_inflows.csv` | Monthly SIP inflow and account statistics |
| `05_category_inflows.csv` | Monthly category-wise net inflows |
| `06_industry_folio_count.csv` | Industry-wise folio counts |
| `07_scheme_performance.csv` | Performance metrics: returns, Sharpe, alpha, beta |
| `08_investor_transactions.csv` | Investor-level transaction data |
| `09_portfolio_holdings.csv` | Scheme portfolio holdings by stock |
| `10_benchmark_indices.csv` | Benchmark index closing values |

## API Information

**Endpoint:** `https://api.mfapi.in/mf/{amfi_code}`

Returns daily NAV data in JSON format. Used by `src/live_nav_fetch.py` for live data ingestion.

## Git Commands

```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
```
