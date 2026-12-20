"""Pull the Scam_Facts table out of the Power BI file so it can be used outside Power BI.

The PBIX stores its data in a compressed VertiPaq model. pbixray decodes it.
Usage:  pip install pbixray pandas
        python scripts/extract_pbix_data.py
Writes data/scam_facts.csv and prints checks against the Power BI KPI cards.
"""
from pathlib import Path

from pbixray import PBIXRay

ROOT = Path(__file__).resolve().parents[1]
PBIX = ROOT / "dashboard" / "visuals completed power bi.pbix"
OUT = ROOT / "data" / "scam_facts.csv"

model = PBIXRay(str(PBIX))
df = model.get_table("Scam_Facts")
df.to_csv(OUT, index=False)

# Same logic as the DAX measures in the report
total_lost = df["Amount_Lost_INR"].sum()
cases = df["Scam_ID"].nunique()
apps = df["App_Name"].nunique()
recovered = df["Outcome_Status"].str.startswith(("Full Recovery", "Partial Recovery")).sum()
print(f"rows written:        {len(df):,} -> {OUT.relative_to(ROOT)}")
print(f"Total Amount Lost:   Rs {total_lost:,.2f}   (Power BI card: Rs 8.68bn)")
print(f"Total Cases:         {cases:,}            (Power BI card: 10K)")
print(f"Avg Loss per Case:   Rs {total_lost / cases:,.2f}   (Power BI: Rs 867,891.59)")
print(f"Total Apps:          {apps}                (Power BI card: 12)")
print(f"Recovery Rate:       {recovered / cases:.2%}")
