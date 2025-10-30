# src/scripts/fetch_raw.py
import requests
import json
from pathlib import Path
from datetime import datetime

OUT = Path("data/raw")
OUT.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT / "events_raw.json"

# Ejemplo: USGS last 30 days - all earthquakes (ajusta si usas otro endpoint)
URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson"

def fetch_and_save(url=URL, out_file=OUT_FILE):
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    data = r.json()
    metadata = {
        "fetched_at_utc": datetime.utcnow().isoformat() + "Z",
        "source_url": url
    }
    # Guardamos en un objeto con metadata y la respuesta cruda
    payload = {"metadata": metadata, "data": data}
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"Guardado crudo en {out_file}")

if __name__ == "__main__":
    fetch_and_save()
