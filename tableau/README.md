# Tableau Public rebuild: Financial-Loss Overview

**Live dashboard:** [Betting and Gaming App Scam Analysis - Financial Loss Overview](https://public.tableau.com/app/profile/soham.asutkar/viz/BettingandGamingAppScamAnalysis-FinancialLossOverview/Financial-LossOverview)

This is page 1 of the Power BI report (the financial-loss overview), rebuilt in Tableau Public from the same data.

[![Tableau Public dashboard](https://public.tableau.com/static/images/Be/BettingandGamingAppScamAnalysis-FinancialLossOverview/Financial-LossOverview/1.png)](https://public.tableau.com/app/profile/soham.asutkar/viz/BettingandGamingAppScamAnalysis-FinancialLossOverview/Financial-LossOverview)

## What is on the page

| Power BI page 1 | Tableau rebuild |
|---|---|
| KPI cards: total amount lost, avg loss per case, total cases, total apps | **KPI Summary** sheet (adds recovery rate) |
| Amount lost by year/quarter | **Loss Trend by Quarter** line chart |
| Amount lost by scam type | **Loss by Scam Type** bar chart, sorted |
| App table: cases, total lost, avg loss per case | **App Performance** bars, sorted by total lost |
| Slicers: report year, quarter, app category, user state | Four dropdown filters, each applied to every sheet |

## Data

`data/scam_facts.csv` (10,000 rows) was pulled straight out of the PBIX with `scripts/extract_pbix_data.py`, so Tableau and Power BI read identical rows. Every row has `Is_Data_Synthetic = 1`: this is a synthetic practice dataset, not official complaint statistics.

## DAX measures and their Tableau equivalents

| Power BI (DAX) | Tableau calculated field |
|---|---|
| `Total Amount Lost (₹) = SUM(Amount_Lost_INR)` | `Total Amount Lost = SUM([Amount Lost INR])` |
| `Total Cases = DISTINCTCOUNT(Scam_ID)` | `Total Cases = COUNTD([Scam ID])` |
| `Avg Loss per Case (₹) = DIVIDE([Total Amount Lost], [Total Cases])` | `Avg Loss per Case = SUM([Amount Lost INR]) / COUNTD([Scam ID])` |
| `Total Apps = DISTINCTCOUNT(App_Name)` | `Total Apps = COUNTD([App Name])` |
| `Recovery Rate = (Full + Partial Recovery cases) / Total Cases` | `COUNTD(IF STARTSWITH([Outcome Status],'Full Recovery') OR STARTSWITH([Outcome Status],'Partial Recovery') THEN [Scam ID] END) / COUNTD([Scam ID])` |

## Check against Power BI

With no filters applied, both tools show the same numbers:

| Metric | Value |
|---|---|
| Total amount lost | ₹8,678,915,946.04 (₹8.68B) |
| Avg loss per case | ₹867,891.59 (₹867.89K) |
| Total cases | 10,000 |
| Total apps | 12 |
| Recovery rate | 35.45% |
