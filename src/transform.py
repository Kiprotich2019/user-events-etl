import pandas as pd

def _norm_cols(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df

def clean_events(df: pd.DataFrame) -> pd.DataFrame:
    out = _norm_cols(df)

    # strip identifiers
    for c in ["event_id", "user_id", "session_id", "event_type", "product_id", "search_query"]:
        if c in out.columns:
            out[c] = out[c].astype("string").str.strip()

    if "event_time" in out.columns:
        out["event_time"] = pd.to_datetime(out["event_time"], errors="coerce")

    if "value" in out.columns:
        out["value"] = pd.to_numeric(out["value"], errors="coerce")

    if "event_id" in out.columns:
        out = out.drop_duplicates(subset=["event_id"], keep="last")

    return out

def clean_sessions(df: pd.DataFrame) -> pd.DataFrame:
    out = _norm_cols(df)

    for c in ["session_id", "user_id", "device", "country", "traffic_source"]:
        if c in out.columns:
            out[c] = out[c].astype("string").str.strip()

    if "session_start" in out.columns:
        out["session_start"] = pd.to_datetime(out["session_start"], errors="coerce")

    if "session_id" in out.columns:
        out = out.drop_duplicates(subset=["session_id"], keep="last")

    return out
