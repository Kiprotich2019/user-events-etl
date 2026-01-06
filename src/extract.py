from pathlib import Path
import json
import pandas as pd

RAW_DIR = Path("data/raw")

def extract_csv(filename: str) -> pd.DataFrame:
    return pd.read_csv(RAW_DIR / filename)

def extract_json(filename: str) -> pd.DataFrame:
    with open(RAW_DIR / filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and "items" in data:
        data = data["items"]
    return pd.DataFrame(data)
