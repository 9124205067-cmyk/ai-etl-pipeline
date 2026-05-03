# 🚀 AI-Powered ETL Pipeline

An intelligent ETL pipeline that uses Groq LLM to automatically infer data schemas, detect quality issues, clean raw data, load it into PostgreSQL, and display results on a Streamlit dashboard.

---

## 🚀 Features

- ✅ **LLM Schema Inference** — Groq AI reads raw CSV and infers correct data types and quality rules
- ✅ **Automated Data Cleaning** — detects and rejects invalid emails, negative amounts, bad dates
- ✅ **PostgreSQL Integration** — loads clean data into a real database
- ✅ **ETL Logging** — tracks every pipeline run with row counts and issues found
- ✅ **Streamlit Dashboard** — shows AI schema report, clean data, rejected rows, and run history

---

## 🛠️ Tech Stack

| Layer | Tool |
|---|---|
| AI / LLM | Groq API (LLaMA 3.3) |
| Data Processing | Pandas |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Dashboard | Streamlit |
| Language | Python 3.x |

---

## 📁 Project Structure
ai-etl-pipeline/
├── app.py
├── etl_pipeline.py
├── schema_inference.py
├── db_setup.py
├── sample_data.py
├── data/
│   └── raw_orders.csv
├── .env.example
├── requirements.txt
└── README.md
---

## ⚙️ Setup & Run

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/ai-etl-pipeline.git
cd C:\MINI_PROJECTS\ai-etl-pipeline
```

**2. Create virtual environment**
```bash
& 'C:\Users\aysha\AppData\Local\Programs\Python\Python314\python.exe' -m venv venv --without-pip
venv\Scripts\activate
python -m ensurepip --upgrade
```

**3. Install dependencies**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\pip3.exe' install -r requirements.txt
```

**4. Set up database**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\python.exe' db_setup.py
```

**5. Generate sample data**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\python.exe' sample_data.py
```

**6. Run AI schema inference**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\python.exe' schema_inference.py
```

**7. Run ETL pipeline**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\python.exe' etl_pipeline.py
```

**8. Launch dashboard**
```bash
& 'C:\MINI_PROJECTS\ai-etl-pipeline\venv\Scripts\python.exe' -m streamlit run app.py
```
## 📊 Dashboard Preview

The dashboard shows:
- 🤖 **AI Schema Report** — LLM-inferred column types and quality rules
- 📥 **Raw Data** — original ingested data
- ✅ **Clean Data** — rows that passed all quality checks
- ❌ **Rejected Rows** — rows with issues and rejection reasons
- 📊 **ETL Run History** — full log of every pipeline execution

---

## 👤 Author

**Mohamed Aysha**
[GitHub](https://github.com/9124205067-cmyk/ai-etl-pipeline.git)