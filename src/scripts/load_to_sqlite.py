# src/scripts/load_to_sqlite.py - VERSIÓN CORREGIDA
import sqlite3
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text

DB = Path("db/earthquakes.sqlite")
DB.parent.mkdir(parents=True, exist_ok=True)
CSV = Path("data/processed/events_clean.csv")

# 1) Cargar CSV
df = pd.read_csv(CSV)

# 2) Conectar a sqlite via sqlalchemy
engine = create_engine(f"sqlite:///{DB}")
conn = engine.connect()

# 3) Crear schema (ejecutar schema.sql) - USAR text() para convertir strings a objetos ejecutables
schema_sql = Path("sql/schema.sql").read_text()
conn.execute(text("PRAGMA foreign_keys = ON;"))
for stmt in [s.strip() for s in schema_sql.split(";") if s.strip()]:
    conn.execute(text(stmt))

# 4) Insertar lugares en tabla places y mapear place->place_id
places = df[['place']].dropna().drop_duplicates().rename(columns={'place': 'place_text'})
places.to_sql('places', conn, if_exists='append', index=False)

# 5) Map place -> place_id
place_map = pd.read_sql("SELECT place_id, place_text FROM places", conn).set_index('place_text')['place_id'].to_dict()
df['place_id'] = df['place'].map(place_map)

# 6) Preparar events df (drop place column)
events_df = df.copy()
events_df = events_df.drop(columns=['place'])

# 7) Asegurar types compatibles con SQLite: ints/float/strings
events_df.to_sql('events', conn, if_exists='append', index=False)

conn.close()
print(f"Cargado en {DB}")