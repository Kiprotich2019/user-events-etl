from pathlib import Path
from src.extract import extract_csv, extract_json
from src.transform import clean_events, clean_sessions
from src.quality import require_columns, check_null_rate, check_allowed_values
from src.load import run_sql_file, upsert_table

PROCESSED_DIR = Path("data/processed")

EVENT_TYPES = {"page_view","search","click","add_to_cart","purchase","login","logout"}

def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Extract
    events_raw = extract_csv("events.csv")
    sessions_raw = extract_json("sessions.json")

    # Transform
    events = clean_events(events_raw)
    sessions = clean_sessions(sessions_raw)

    # Quality checks
    require_columns(events, ["event_id","user_id","session_id","event_type","event_time"], "events")
    require_columns(sessions, ["session_id","user_id","session_start"], "sessions")

    check_null_rate(events, "event_id", 0.0, "events")
    check_null_rate(sessions, "session_id", 0.0, "sessions")
    check_allowed_values(events, "event_type", EVENT_TYPES, "events")

    # Save processed artifact (nice for reviewers)
    events.to_csv(PROCESSED_DIR / "events_clean.csv", index=False)

    # Load
    run_sql_file("sql/001_create_tables.sql")
    run_sql_file("sql/002_indexes.sql")

    upsert_table(sessions, table="sessions", pk="session_id")
    upsert_table(events, table="events", pk="event_id")

    print("✅ Pipeline completed successfully.")

if __name__ == "__main__":
    main()
