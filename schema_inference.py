import os
import json
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def infer_schema_with_ai(df: pd.DataFrame) -> dict:
    sample = df.head(5).to_string()
    columns = list(df.columns)
    dtypes = df.dtypes.astype(str).to_dict()
    null_counts = df.isnull().sum().to_dict()

    prompt = f"""
You are a senior data engineer. Analyze this dataset and return a JSON schema.

## Column names
{columns}

## Data types detected by pandas
{dtypes}

## Null counts per column
{null_counts}

## Sample data (first 5 rows)
{sample}

## Your task
For each column, return:
1. correct_type: the correct data type (integer, float, string, date, email, boolean)
2. nullable: true or false
3. quality_rule: one validation rule to apply
4. issues_found: any data quality issues you spotted

Respond ONLY as valid JSON in this exact format:
{{
  "columns": {{
    "column_name": {{
      "correct_type": "string",
      "nullable": false,
      "quality_rule": "must not be null",
      "issues_found": "no issues"
    }}
  }},
  "summary": "overall summary of data quality in 2 sentences"
}}
"""

    print("🤖 Sending data to Groq AI for schema inference...")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        max_tokens=2000
    )

    raw = response.choices[0].message.content.strip()

    try:
        if "```json" in raw:
            raw = raw.split("```json")[1].split("```")[0].strip()
        elif "```" in raw:
            raw = raw.split("```")[1].split("```")[0].strip()
        schema = json.loads(raw)
        print("✅ AI schema inference complete!")
        return schema
    except Exception as e:
        print(f"⚠️ Could not parse AI response: {e}")
        return {"columns": {}, "summary": "AI parsing failed"}


def print_schema_report(schema: dict):
    print("\n" + "="*60)
    print("       🔍 AI SCHEMA INFERENCE REPORT")
    print("="*60)

    print(f"\n📋 Summary:\n   {schema.get('summary', 'N/A')}")

    print("\n📊 Column Analysis:")
    print("-"*60)

    for col, details in schema.get("columns", {}).items():
        issues = details.get("issues_found", "none")
        icon = "🔴" if issues != "no issues" and issues != "none" else "✅"
        print(f"\n  {icon} {col}")
        print(f"     Type      : {details.get('correct_type', 'N/A')}")
        print(f"     Nullable  : {details.get('nullable', 'N/A')}")
        print(f"     Rule      : {details.get('quality_rule', 'N/A')}")
        print(f"     Issues    : {issues}")

    print("\n" + "="*60)


if __name__ == "__main__":
    df = pd.read_csv("data/raw_orders.csv")
    schema = infer_schema_with_ai(df)
    print_schema_report(schema)

    with open("data/inferred_schema.json", "w") as f:
        json.dump(schema, f, indent=2)
    print("\n✅ Schema saved to data/inferred_schema.json")