SELECT
    hour_key,
    LPAD(hour_key::VARCHAR, 2, '0') || ':00' AS hour_label
FROM RANGE(24) AS hours(hour_key)
