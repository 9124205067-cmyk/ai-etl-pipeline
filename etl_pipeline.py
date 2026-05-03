import os
import json
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from datetime import datetime
import re

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "etl_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# ─── 1. Extract ───────────────────────────────────────────────
def extract(csv_path="data/raw_orders.csv"):
    df = pd.read_csv(csv_path)
    print(f"📥 Extracted {len(df)} rows from {csv_path}")
    return df

# ─── 2. Transform ─────────────────────────────────────────────
def transform(df: pd.DataFrame, schema: dict) -> tuple:
    clean_rows = []
    rejected_rows = []
    issues_log = []

    for _, row in df.iterrows():
        issues = []

        # Check for null order_id
        if pd.isnull(row.get("order_id")):
            issues.append("null order_id")

        # Check for negative amount
        if pd.notnull(row.get("amount")) and float(row["amount"]) < 0:
            issues.append(f"negative amount: {row['amount']}")

        # Check for invalid email
        email = row.get("email")
        if pd.notnull(email):
            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            if not re.match(pattern, str(email)):
                issues.append(f"invalid email: {email}")

        # Check for invalid date
        order_date = row.get("order_date")
        try:
            if pd.notnull(order_date):
                pd.to_datetime(order_date)
        except Exception:
            issues.append(f"invalid date: {order_date}")

        if issues:
            rejected_rows.append({**row.to_dict(), "rejection_reason": ", ".join(issues)})
            issues_log.extend(issues)
        else:
            clean_row = row.to_dict()
            clean_row["order_date"] = pd.to_datetime(clean_row["order_date"]).date()
            clean_rows.append(clean_row)

    clean_df = pd.DataFrame(clean_rows)
    rejected_df = pd.DataFrame(rejected_rows)

    print(f"✅ Clean rows   : {len(clean_df)}")
    print(f"❌ Rejected rows: {len(rejected_df)}")

    return clean_df, rejected_df, issues_log

# ─── 3. Load ──────────────────────────────────────────────────
def load(df_raw: pd.DataFrame, df_clean: pd.DataFrame, issues_log: list, rejected_df: pd.DataFrame):
    try:
        # Load raw data
        df_raw.to_sql("raw_orders", engine, if_exists="replace", index=False)
        print("✅ Raw data loaded into raw_orders table")

        # Load clean data
        if not df_clean.empty:
            df_clean.to_sql("clean_orders", engine, if_exists="replace", index=False)
            print("✅ Clean data loaded into clean_orders table")

        # Save rejected rows to CSV
        if not rejected_df.empty:
            rejected_df.to_csv("data/rejected_rows.csv", index=False)
            print(f"⚠️  {len(rejected_df)} rejected rows saved to data/rejected_rows.csv")

        # Log the ETL run
        with engine.connect() as conn:
            conn.execute(text("""
                INSERT INTO etl_logs (run_at, total_rows, clean_rows, rejected_rows, issues_found)
                VALUES (:run_at, :total, :clean, :rejected, :issues)
            """), {
                "run_at": datetime.now(),
                "total": len(df_raw),
                "clean": len(df_clean),
                "rejected": len(rejected_df),
                "issues": ", ".join(issues_log[:10])
            })
            conn.commit()
        print("✅ ETL run logged to etl_logs table")

    except Exception as e:
        print(f"❌ Error loading data: {e}")

# ─── 4. Run full pipeline ─────────────────────────────────────
def run_pipeline():
    print("\n" + "="*55)
    print("       🚀 AI-POWERED ETL PIPELINE STARTING")
    print("="*55)

    # Load AI schema
    schema = {}
    if os.path.exists("data/inferred_schema.json"):
        with open("data/inferred_schema.json") as f:
            schema = json.load(f)
        print("✅ AI schema loaded from data/inferred_schema.json")
    else:
        print("⚠️  No schema found — run schema_inference.py first!")

    # Run ETL
    print("\n📥 STEP 1 — EXTRACT")
    print("-"*55)
    df_raw = extract()

    print("\n🔄 STEP 2 — TRANSFORM")
    print("-"*55)
    df_clean, df_rejected, issues_log = transform(df_raw, schema)

    print("\n📤 STEP 3 — LOAD")
    print("-"*55)
    load(df_raw, df_clean, issues_log, df_rejected)

    print("\n" + "="*55)
    print("       ✅ ETL PIPELINE COMPLETE!")
    print("="*55 + "\n")

    return df_raw, df_clean, df_rejected

if __name__ == "__main__":
    run_pipeline()