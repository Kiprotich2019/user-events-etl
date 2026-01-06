CREATE TABLE IF NOT EXISTS sessions (
  session_id TEXT PRIMARY KEY,
  user_id TEXT,
  device TEXT,
  country TEXT,
  traffic_source TEXT,
  session_start TIMESTAMP
);

CREATE TABLE IF NOT EXISTS events (
  event_id TEXT PRIMARY KEY,
  user_id TEXT,
  session_id TEXT REFERENCES sessions(session_id),
  event_type TEXT,
  event_time TIMESTAMP,
  product_id TEXT,
  search_query TEXT,
  value NUMERIC
);
