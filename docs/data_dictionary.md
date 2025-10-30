# Diccionario de datos — events_clean.csv

Formato: CSV, UTF-8

Campos:

- id (string) — Identificador único del evento proporcionado por la API. Regla: obligatorio; duplicados eliminados.
- time_epoch_ms (integer) — Tiempo original en epoch milliseconds.
- time_utc (string, ISO8601 UTC) — Tiempo convertido a 'YYYY-MM-DDTHH:MM:SSZ'. Regla: obligatorio; registros con time en futuro se eliminaron.
- mag (float) — Magnitud del sismo. Valores fuera de [-1, 10] marcados como outlier y seteados a NaN (flag mag_outlier).
- mag_type (string) — Tipo de magnitud (e.g., mw, ml).
- place (string) — Texto descriptivo de la ubicación (crudo).
- lat (float) — Latitud en grados decimales. Regla: -90 <= lat <= 90. Invalidos se eliminaron.
- lon (float) — Longitud en grados decimales. Regla: -180 <= lon <= 180. Invalidos se eliminaron.
- depth_km (float) — Profundidad en kilómetros. Regla: depth_km < 0 -> flag depth_negative y set a NaN.
- type (string) — tipo del evento (earthquake, etc.)
- status (string) — estado del registro (reviewed, automatic).
- tsunami (integer) — indicador tsunami (0/1).
- url (string) — URL de detalle del evento.
- felt (integer) — número de reportes 'felt'.
- cdi (float) — intensidad ciudadana.
- mmi (float) — intensidad instrumental.
- sig (integer) — significance.
- nst (integer) — estaciones reporting.
- dmin (float) — distancia.
- rms (float) — root mean square.
- gap (float) — gap.
- title (string) — título.
- mag_missing (boolean) — True si mag es NaN.
- mag_outlier (boolean) — True si mag fuera de [-1,10].
- depth_negative (boolean) — True si depth_km originalmente negativo.
