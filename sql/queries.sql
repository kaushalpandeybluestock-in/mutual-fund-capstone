-- ============================================================
-- Mutual Fund Analytics Capstone — 10 Analytical SQL Queries
-- ============================================================

-- 1. Top 5 fund houses by AUM (latest period)
SELECT f.fund_house,
       fa.aum_lakh_crore,
       fa.num_schemes
FROM fact_aum fa
JOIN dim_fund f ON f.fund_house = fa.fund_house
WHERE fa.date = (SELECT MAX(date) FROM fact_aum)
ORDER BY fa.aum_lakh_crore DESC
LIMIT 5;

-- 2. Average NAV per month for each fund (2024)
SELECT f.scheme_name,
       d.year_month,
       ROUND(AVG(fn.nav), 2) AS avg_nav
FROM fact_nav fn
JOIN dim_fund f ON fn.amfi_code = f.amfi_code
JOIN dim_date d ON fn.date = d.date
WHERE d.year = 2024
GROUP BY f.scheme_name, d.year_month
ORDER BY f.scheme_name, d.year_month;

-- 3. SIP YoY growth rate
SELECT STRFTIME('%Y', month || '-01') AS year,
       SUM(sip_inflow_crore) AS total_sip_inflow,
       ROUND((SUM(sip_inflow_crore) - LAG(SUM(sip_inflow_crore)) OVER (ORDER BY STRFTIME('%Y', month || '-01'))) /
             LAG(SUM(sip_inflow_crore)) OVER (ORDER BY STRFTIME('%Y', month || '-01')) * 100, 2) AS yoy_growth_pct
FROM fact_sip
GROUP BY year
ORDER BY year;

-- 4. Total transaction amount by state (top 10)
SELECT state,
       COUNT(*) AS txn_count,
       SUM(amount_inr) AS total_amount,
       ROUND(AVG(amount_inr), 0) AS avg_ticket_size
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10;

-- 5. Funds with expense ratio < 1%
SELECT scheme_name,
       fund_house,
       expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct;

-- 6. Total AUM trend by year
SELECT STRFTIME('%Y', date) AS year,
       ROUND(SUM(aum_lakh_crore), 2) AS total_aum_lakh_cr
FROM fact_aum
GROUP BY year
ORDER BY year;

-- 7. Category-wise net inflow for last 6 months
SELECT ci.category,
       ci.month,
       ci.net_inflow_crore
FROM fact_category_inflows ci
WHERE ci.month >= (SELECT MAX(month) FROM fact_category_inflows)
ORDER BY ci.category, ci.month;

-- 8. SIP vs Redemption ratio by city tier
SELECT city_tier,
       SUM(CASE WHEN transaction_type = 'SIP' THEN amount_inr ELSE 0 END) AS sip_amount,
       SUM(CASE WHEN transaction_type = 'Redemption' THEN amount_inr ELSE 0 END) AS redemption_amount,
       ROUND(1.0 * SUM(CASE WHEN transaction_type = 'SIP' THEN amount_inr ELSE 0 END) /
             NULLIF(SUM(CASE WHEN transaction_type = 'Redemption' THEN amount_inr ELSE 0 END), 0), 2) AS sip_redemption_ratio
FROM fact_transactions
GROUP BY city_tier;

-- 9. Funds with highest alpha (top 5)
SELECT f.scheme_name,
       f.fund_house,
       fp.alpha,
       fp.sharpe_ratio,
       fp.return_3yr_pct
FROM fact_performance fp
JOIN dim_fund f ON fp.amfi_code = f.amfi_code
ORDER BY fp.alpha DESC
LIMIT 5;

-- 10. Risk grade distribution with average returns
SELECT fp.risk_grade,
       COUNT(*) AS fund_count,
       ROUND(AVG(fp.return_3yr_pct), 2) AS avg_3yr_return,
       ROUND(AVG(fp.sharpe_ratio), 4) AS avg_sharpe,
       ROUND(AVG(fp.max_drawdown_pct), 2) AS avg_max_drawdown
FROM fact_performance fp
GROUP BY fp.risk_grade
ORDER BY avg_3yr_return DESC;