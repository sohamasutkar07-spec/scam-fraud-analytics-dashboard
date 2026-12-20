# Resume Bullets — Scam & Fraud Analytics Dashboard

Use only statements you can demonstrate from your Power BI file.

## Project entry

**Scam & Fraud Analytics Dashboard | Power BI**

- Built a multi-page Power BI dashboard to explore 10,000 recorded cases across 12 apps, with headline metrics for total amount lost (approximately ₹8.68bn) and average loss per case (approximately ₹867.89K), as shown in the report.
- Created interactive report views for scam-type losses, app-level case and loss comparisons, year/quarter trends, age-group and platform analysis, state-level loss patterns, complaint sources, and recovery outcomes.
- Added slicers for reporting year/quarter, app category/name, user state, age group, gender, platform type, complaint source, outcome status, and ban status to support filtered investigation.
- Presented detailed app and case tables alongside trend, bar, donut, and map visuals to help users explore how reported cases and losses vary across dimensions.

**Important:** The source dataset provenance and full model logic are not documented in the screenshots alone. Verify the KPI definitions and any DAX / Power Query techniques in the PBIX before listing those as skills.

## Current resume entry (December 2026)

This is the version used on the resume now. The numbers were rechecked against `data/scam_facts.csv` (10,000 rows, all synthetic).

**Betting & Gaming App Scam Analysis Dashboard** | *Python, Power BI, DAX, Tableau*

- Cleaned 10,000 complaint records in Python and built a 4-page Power BI report covering ₹8.68 billion in losses from 12 apps.
- Wrote DAX measures (Total Loss, Avg Loss per Case, Recovery Rate) showing users aged 18-24 lost ₹3.18 billion and Android made up ~56% of cases; mapped losses and recovery by state and recommended focusing recovery work on Odisha, Assam and Andhra Pradesh.
- Added drill-through, slicers and bookmarks so users can open any single complaint and compare 5 reporting channels.
- Rebuilt the financial-loss overview in Tableau Public, mapping the DAX measures to calculated fields; its KPIs match Power BI exactly. Live: https://public.tableau.com/app/profile/soham.asutkar/viz/BettingandGamingAppScamAnalysis-FinancialLossOverview/Financial-LossOverview

## Interview talking points

**What business problem does it explore?**  
It presents a structured way to inspect reported scam cases and financial-loss amounts across scam types, apps, demographics, states, complaint channels, and recovery outcomes.

**What does the dashboard let a user do?**  
Filter the report by time period and selected categorical dimensions, compare app- and state-level results, and inspect detailed case records.

**What limitations should you acknowledge?**  
The dashboard screenshots do not establish source-data provenance or prove causation. Financial figures should be interpreted using the measure definitions and data-quality checks available in the PBIX model.
