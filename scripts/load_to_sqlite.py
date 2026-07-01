from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DB_PATH = BASE_DIR / "renewable_energy_demo.db"

tables = {
    "facilities": "facilities.csv",
    "generators": "generators.csv",
    "feedstock_loads": "feedstock_loads.csv",
    "production": "production.csv",
    "environmental_credits": "environmental_credits.csv",
    "market_prices": "market_prices.csv",
    "offtake_contracts": "offtake_contracts.csv",
    "revenue_reconciliation": "revenue_reconciliation.csv",
    "audit_documents": "audit_documents.csv",
}

conn = sqlite3.connect(DB_PATH)

for table_name, file_name in tables.items():
    file_path = DATA_DIR / file_name
    df = pd.read_csv(file_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {file_name} into table: {table_name}")

conn.close()
print(f"\nDatabase created: {DB_PATH}")