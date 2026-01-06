# User Events ETL Pipeline

This repo is a small end-to-end ETL pipeline for typical product/app event logs.
It reads raw events from CSV and session metadata from JSON, cleans them with pandas,
runs a few data quality checks, and loads final tables into PostgreSQL.

## What’s included
- Raw data in `data/raw/` (events + sessions)
- Transformations in `src/transform.py`
- Quality checks in `src/quality.py`
- Postgres schema in `sql/`
- One command to run the pipeline

## Setup
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

Update `.env` with your Postgres credentials.

Create the database (example):
```sql
CREATE DATABASE etl_demo;
```

## Run
```bash
python run_pipeline.py
```

## Tables created
- `sessions`
- `events`
