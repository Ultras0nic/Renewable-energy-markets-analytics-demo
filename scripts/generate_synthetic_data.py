"""
Generates synthetic CSV datasets for the renewable energy markets analytics demo.
All data is fictional and created for portfolio demonstration.
"""

import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

output_dir = Path("data")
output_dir.mkdir(exist_ok=True)

months = pd.date_range("2025-01-01", periods=6, freq="MS").strftime("%Y-%m").tolist()

facilities = pd.DataFrame({
    "facility_id": ["F001", "F002", "F003"],
    "facility_name": ["Bay State AD Facility", "Pioneer Valley Organics", "South Shore Bioenergy"],
    "state": ["MA", "MA", "MA"],
    "facility_type": ["Anaerobic Digestion", "Anaerobic Digestion", "Biogas-to-Electricity"],
    "feedstock_type": ["Food Waste", "Food Waste + FOG", "Food Waste"],
    "monthly_capacity_tons": [4500, 3800, 3000],
    "accepts_packaged_food": [True, True, False]
})

generators = pd.DataFrame({
    "generator_id": [f"G{i:03d}" for i in range(1, 11)],
    "generator_type": np.random.choice(
        ["Grocery", "Food Manufacturer", "University", "Hospital", "Restaurant Group"],
        10
    ),
    "city": np.random.choice(["Boston", "Worcester", "Cambridge", "Quincy", "Lowell"], 10),
    "state": ["MA"] * 10,
    "estimated_food_waste_tons_per_week": np.round(np.random.uniform(0.3, 3.0, 10), 2)
})
generators["subject_to_ma_organics_ban"] = generators["estimated_food_waste_tons_per_week"] >= 0.5

feedstock_rows = []
for month in months:
    for generator_id in generators["generator_id"]:
        facility_id = np.random.choice(facilities["facility_id"])
        gross_tons = np.random.uniform(20, 160)
        contamination_rate = np.random.uniform(0.01, 0.12)
        rejected_tons = gross_tons * contamination_rate
        accepted_tons = gross_tons - rejected_tons
        feedstock_rows.append({
            "month": month,
            "generator_id": generator_id,
            "facility_id": facility_id,
            "gross_tons": round(gross_tons, 2),
            "contamination_rate": round(contamination_rate, 3),
            "accepted_tons": round(accepted_tons, 2),
            "rejected_tons": round(rejected_tons, 2),
            "requires_depackaging": np.random.choice([True, False], p=[0.35, 0.65])
        })

feedstock_loads = pd.DataFrame(feedstock_rows)

production_rows = []
for month in months:
    for _, f in facilities.iterrows():
        accepted = feedstock_loads[
            (feedstock_loads["month"] == month) &
            (feedstock_loads["facility_id"] == f["facility_id"])
        ]["accepted_tons"].sum()

        biogas_mmbtu = accepted * np.random.uniform(2.5, 4.2)
        rng_mmbtu = biogas_mmbtu * np.random.uniform(0.55, 0.78) if f["facility_type"] == "Anaerobic Digestion" else 0
        electricity_mwh = biogas_mmbtu * np.random.uniform(0.18, 0.28) if f["facility_type"] == "Biogas-to-Electricity" else 0

        production_rows.append({
            "month": month,
            "facility_id": f["facility_id"],
            "accepted_tons": round(accepted, 2),
            "biogas_mmbtu": round(biogas_mmbtu, 2),
            "rng_mmbtu": round(rng_mmbtu, 2),
            "electricity_mwh": round(electricity_mwh, 2),
            "downtime_hours": round(np.random.uniform(0, 40), 1),
            "data_quality_flag": np.random.choice(["OK", "Review"], p=[0.85, 0.15])
        })

production = pd.DataFrame(production_rows)

credit_types = ["RIN", "LCFS", "REC", "Carbon Credit"]
credit_rows = []
for _, row in production.iterrows():
    for credit_type in credit_types:
        if credit_type == "REC" and row["electricity_mwh"] == 0:
            continue
        if credit_type in ["RIN", "LCFS"] and row["rng_mmbtu"] == 0:
            continue

        base_qty = row["rng_mmbtu"] * np.random.uniform(0.08, 0.18) if credit_type != "REC" else row["electricity_mwh"]
        generated = max(base_qty, 0)
        verified = generated * np.random.uniform(0.75, 1.0)
        sold = verified * np.random.uniform(0.40, 0.95)

        credit_rows.append({
            "month": row["month"],
            "facility_id": row["facility_id"],
            "credit_type": credit_type,
            "vintage": row["month"][:4],
            "quantity_generated": round(generated, 2),
            "quantity_verified": round(verified, 2),
            "quantity_sold": round(sold, 2),
            "status": np.random.choice(["Verified", "Pending", "Sold"], p=[0.35, 0.25, 0.40])
        })

credits = pd.DataFrame(credit_rows)

price_rows = []
for month in months:
    for credit_type in credit_types:
        avg_price = {
            "RIN": np.random.uniform(0.7, 1.6),
            "LCFS": np.random.uniform(55, 95),
            "REC": np.random.uniform(15, 35),
            "Carbon Credit": np.random.uniform(8, 25)
        }[credit_type]

        price_rows.append({
            "month": month,
            "credit_type": credit_type,
            "avg_market_price": round(avg_price, 2),
            "low_price": round(avg_price * 0.85, 2),
            "high_price": round(avg_price * 1.15, 2)
        })

market_prices = pd.DataFrame(price_rows)

contracts = pd.DataFrame({
    "contract_id": ["C001", "C002", "C003", "C004"],
    "facility_id": ["F001", "F001", "F002", "F003"],
    "counterparty": ["Utility A", "Fuel Buyer B", "Credit Broker C", "Power Buyer D"],
    "product_type": ["RNG", "RIN", "LCFS", "Electricity"],
    "pricing_type": ["Index-based", "Market", "Fixed", "Index-based"],
    "start_date": ["2024-01-01", "2024-06-01", "2025-01-01", "2024-03-01"],
    "end_date": ["2026-12-31", "2025-09-30", "2026-03-31", "2025-08-31"],
    "contracted_volume": [12000, 2500, 1800, 4000],
    "amendment_status": ["None", "Pending", "None", "Review"]
})

revenue_rows = []
for _, p in production.iterrows():
    energy_revenue = p["rng_mmbtu"] * np.random.uniform(8, 14) + p["electricity_mwh"] * np.random.uniform(45, 85)

    facility_credits = credits[
        (credits["month"] == p["month"]) &
        (credits["facility_id"] == p["facility_id"])
    ]

    credit_revenue = 0
    for _, c in facility_credits.iterrows():
        price = market_prices[
            (market_prices["month"] == c["month"]) &
            (market_prices["credit_type"] == c["credit_type"])
        ]["avg_market_price"].iloc[0]
        credit_revenue += c["quantity_sold"] * price

    expected_revenue = energy_revenue + credit_revenue
    booked_revenue = expected_revenue * np.random.uniform(0.92, 1.08)
    variance = booked_revenue - expected_revenue

    revenue_rows.append({
        "month": p["month"],
        "facility_id": p["facility_id"],
        "energy_revenue": round(energy_revenue, 2),
        "credit_revenue": round(credit_revenue, 2),
        "expected_revenue": round(expected_revenue, 2),
        "booked_revenue": round(booked_revenue, 2),
        "variance": round(variance, 2),
        "reconciliation_status": "Review" if abs(variance) > expected_revenue * 0.05 else "OK"
    })

revenue = pd.DataFrame(revenue_rows)

audit_rows = []
doc_types = ["Production Report", "Credit Verification", "Contract Amendment", "Revenue Reconciliation"]
for month in months:
    for facility_id in facilities["facility_id"]:
        for doc in doc_types:
            audit_rows.append({
                "month": month,
                "facility_id": facility_id,
                "document_type": doc,
                "status": np.random.choice(["Received", "Pending", "Missing", "Late"], p=[0.65, 0.18, 0.08, 0.09])
            })

audit_documents = pd.DataFrame(audit_rows)

datasets = {
    "facilities.csv": facilities,
    "generators.csv": generators,
    "feedstock_loads.csv": feedstock_loads,
    "production.csv": production,
    "environmental_credits.csv": credits,
    "market_prices.csv": market_prices,
    "offtake_contracts.csv": contracts,
    "revenue_reconciliation.csv": revenue,
    "audit_documents.csv": audit_documents
}

for filename, df in datasets.items():
    df.to_csv(output_dir / filename, index=False)

print("Synthetic datasets created in /data")