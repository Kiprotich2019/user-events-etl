import pandas as pd

def require_columns(df: pd.DataFrame, cols: list[str], name: str) -> None:
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: missing required columns: {missing}")

def check_null_rate(df: pd.DataFrame, col: str, max_null_rate: float, name: str) -> None:
    if col not in df.columns:
        return
    rate = df[col].isna().mean()
    if rate > max_null_rate:
        raise ValueError(f"{name}: null rate too high for '{col}': {rate:.2%} > {max_null_rate:.2%}")

def check_allowed_values(df: pd.DataFrame, col: str, allowed: set[str], name: str) -> None:
    if col not in df.columns:
        return
    bad = df[col].dropna().astype(str).apply(lambda x: x not in allowed)
    if bad.any():
        raise ValueError(f"{name}: '{col}' has values outside the allowed set.")
