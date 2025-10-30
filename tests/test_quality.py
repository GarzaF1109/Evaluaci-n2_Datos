# tests/test_quality.py
import sqlite3
import pytest
from pathlib import Path
from datetime import datetime, timezone

DB = Path("db/earthquakes.sqlite")

@pytest.fixture(scope="module")
def conn():
    assert DB.exists(), "Base de datos no encontrada: db/earthquakes.sqlite"
    c = sqlite3.connect(str(DB))
    yield c
    c.close()

def test_unique_ids(conn):
    cur = conn.cursor()
    cur.execute("SELECT id, COUNT(*) c FROM events GROUP BY id HAVING c > 1")
    rows = cur.fetchall()
    assert len(rows) == 0, f"IDs duplicados: {rows}"

def test_mag_range(conn):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM events WHERE mag IS NOT NULL AND (mag < -1 OR mag > 10)")
    c = cur.fetchone()[0]
    assert c == 0, f"Magnitudes fuera de rango detectadas: {c}"

def test_depth_non_negative_or_null(conn):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM events WHERE depth_km < 0")
    c = cur.fetchone()[0]
    assert c == 0, f"Depth negative values present: {c}"

def test_lat_lon_ranges(conn):
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM events WHERE lat IS NULL OR lon IS NULL OR lat < -90 OR lat > 90 OR lon < -180 OR lon > 180")
    c = cur.fetchone()[0]
    assert c == 0, "Invalid lat/lon values present"

def test_time_not_future(conn):
    cur = conn.cursor()
    cur.execute("SELECT time_utc FROM events")
    rows = cur.fetchall()
    now = datetime.utcnow().replace(tzinfo=timezone.utc)
    # convert string to datetime naive UTC
    for (t,) in rows:
        if t is None:
            pytest.fail("Found event with null time_utc")
        dt = datetime.fromisoformat(t.replace("Z", "+00:00"))
        assert dt <= now, f"Event time in future: {t}"
