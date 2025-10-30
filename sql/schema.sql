-- sql/schema.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS places (
    place_id INTEGER PRIMARY KEY AUTOINCREMENT,
    place_text TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS events (
    id TEXT PRIMARY KEY,                -- id de la API
    time_utc TEXT NOT NULL,             -- ISO8601 UTC
    time_epoch_ms INTEGER,
    mag REAL,
    mag_type TEXT,
    place_id INTEGER,
    lat REAL,
    lon REAL,
    depth_km REAL,
    type TEXT,
    status TEXT,
    tsunami INTEGER,
    url TEXT,
    felt INTEGER,
    cdi REAL,
    mmi REAL,
    sig INTEGER,
    nst INTEGER,
    dmin REAL,
    rms REAL,
    gap REAL,
    title TEXT,
    mag_missing INTEGER DEFAULT 0,      -- 0/1
    mag_outlier INTEGER DEFAULT 0,
    depth_negative INTEGER DEFAULT 0,
    FOREIGN KEY (place_id) REFERENCES places(place_id)
);

CREATE INDEX IF NOT EXISTS idx_events_time ON events(time_utc);
CREATE INDEX IF NOT EXISTS idx_events_mag ON events(mag);
CREATE INDEX IF NOT EXISTS idx_events_latlon ON events(lat, lon);
