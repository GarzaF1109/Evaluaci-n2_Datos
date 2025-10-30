-- sql/verification_queries.sql

-- 1. conteo total eventos
SELECT COUNT(*) AS total_events FROM events;

-- 2. registros sin coordenadas
SELECT COUNT(*) AS without_coords FROM events WHERE lat IS NULL OR lon IS NULL;

-- 3. min/max mag
SELECT MIN(mag) AS min_mag, MAX(mag) AS max_mag FROM events;

-- 4. mag fuera de rango [-1, 10]
SELECT COUNT(*) AS mag_out_of_range FROM events WHERE mag < -1 OR mag > 10;

-- 5. depth negative (should be null or flagged)
SELECT COUNT(*) AS depth_negative_count FROM events WHERE depth_negative = 1;

-- 6. lat lon ranges
SELECT COUNT(*) AS lat_invalid FROM events WHERE lat < -90 OR lat > 90;
SELECT COUNT(*) AS lon_invalid FROM events WHERE lon < -180 OR lon > 180;

-- 7. time in future
SELECT COUNT(*) AS time_future FROM events WHERE datetime(time_utc) > datetime('now');

-- 8. ids duplicates (should be 0)
SELECT id, COUNT(*) c FROM events GROUP BY id HAVING c > 1;

-- 9. sample rows with important flags
SELECT id, time_utc, mag, mag_missing, mag_outlier, depth_negative FROM events ORDER BY time_utc DESC LIMIT 20;
