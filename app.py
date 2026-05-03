import streamlit as st
import pandas as pd
import json
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "etl_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# ─── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="AI ETL Pipeline",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 AI-Powered ETL Pipeline Dashboard")
st.markdown("LLM-based schema inference + automated data quality pipeline")
st.divider()

# ─── Top metrics ──────────────────────────────────────────────
try:
    with engine.connect() as conn:
        logs = pd.read_sql("SELECT * FROM etl_logs ORDER BY run_at DESC LIMIT 1", conn)
        raw_count = pd.read_sql("SELECT COUNT(*) as count FROM raw_orders", conn).iloc[0]["count"]
        clean_count = pd.read_sql("SELECT COUNT(*) as count FROM clean_orders", conn).iloc[0]["count"]

    if not logs.empty:
        last = logs.iloc[0]
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Rows Ingested", int(raw_count))
        col2.metric("Clean Rows Loaded", int(clean_count))
        col3.metric("Rejected Rows", int(last["rejected_rows"]), delta=f"-{int(last['rejected_rows'])}", delta_color="inverse")
        col4.metric("Last Run", str(last["run_at"].strftime("%Y-%m-%d %H:%M")))
except Exception as e:
    st.error(f"❌ Database connection failed: {e}")
    st.stop()

st.divider()

# ─── AI schema report ─────────────────────────────────────────
st.subheader("🤖 AI Schema Inference Report")
if os.path.exists("data/inferred_schema.json"):
    with open("data/inferred_schema.json") as f:
        schema = json.load(f)

    st.info(f"📋 **Summary:** {schema.get('summary', 'N/A')}")

    schema_rows = []
    for col, details in schema.get("columns", {}).items():
        issues = details.get("issues_found", "none")
        schema_rows.append({
            "Column": col,
            "Type": details.get("correct_type", "N/A"),
            "Nullable": details.get("nullable", "N/A"),
            "Quality Rule": details.get("quality_rule", "N/A"),
            "Issues Found": issues
        })

    schema_df = pd.DataFrame(schema_rows)
    st.dataframe(schema_df, use_container_width=True)
else:
    st.warning("⚠️ No schema file found. Run schema_inference.py first!")

st.divider()

# ─── Raw data ─────────────────────────────────────────────────
st.subheader("📥 Raw Data")
try:
    with engine.connect() as conn:
        raw_df = pd.read_sql("SELECT * FROM raw_orders", conn)
    st.dataframe(raw_df, use_container_width=True)
except:
    st.warning("No raw data found.")

st.divider()

# ─── Clean data ───────────────────────────────────────────────
st.subheader("✅ Clean Data")
try:
    with engine.connect() as conn:
        clean_df = pd.read_sql("SELECT * FROM clean_orders", conn)
    st.dataframe(clean_df, use_container_width=True)
except:
    st.warning("No clean data found.")

st.divider()

# ─── Rejected rows ────────────────────────────────────────────
st.subheader("❌ Rejected Rows")
if os.path.exists("data/rejected_rows.csv"):
    rejected_df = pd.read_csv("data/rejected_rows.csv")
    st.dataframe(rejected_df, use_container_width=True)
else:
    st.info("No rejected rows file found.")

st.divider()

# ─── ETL logs ─────────────────────────────────────────────────
st.subheader("📊 ETL Run History")
try:
    with engine.connect() as conn:
        logs_df = pd.read_sql("SELECT * FROM etl_logs ORDER BY run_at DESC", conn)
    st.dataframe(logs_df, use_container_width=True)
except:
    st.warning("No ETL logs found.")

# ─── Re-run pipeline button ───────────────────────────────────
st.divider()
if st.button("🔄 Re-run ETL Pipeline"):
    with st.spinner("Running pipeline..."):
        from etl_pipeline import run_pipeline
        run_pipeline()
    st.success("✅ Pipeline complete! Refresh the page to see updated results.")