import psycopg2
import pandas as pd
from psycopg2.extras import execute_values
from .utils import db_config

def run_sql_file(path: str) -> None:
    cfg = db_config()
    with psycopg2.connect(**cfg) as conn, conn.cursor() as cur:
        with open(path, "r", encoding="utf-8") as f:
            cur.execute(f.read())
        conn.commit()

def upsert_table(df: pd.DataFrame, table: str, pk: str) -> None:
    cfg = db_config()

    df2 = df.copy()
    df2 = df2.astype(object)               
    df2 = df2.where(pd.notna(df2), None)   

    cols = list(df2.columns)
    rows = [tuple(r) for r in df2.itertuples(index=False, name=None)]

    set_clause = ",".join([f"{c}=EXCLUDED.{c}" for c in cols if c != pk])
    sql = (
        f"INSERT INTO {table} ({','.join(cols)}) VALUES %s "
        f"ON CONFLICT ({pk}) DO UPDATE SET {set_clause}"
    )

    with psycopg2.connect(**cfg) as conn, conn.cursor() as cur:
        execute_values(cur, sql, rows)
        conn.commit()
