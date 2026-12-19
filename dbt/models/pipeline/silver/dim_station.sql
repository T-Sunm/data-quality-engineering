WITH cities AS (
    SELECT * FROM (VALUES
        ('ha-noi', 'Hà Nội', 'North'),
        ('bac-ninh', 'Bắc Ninh', 'North'),
        ('ha-long', 'Hạ Long', 'North'),
        ('quang-ninh', 'Quảng Ninh', 'North'),
        ('lao-cai', 'Lào Cai', 'North'),
        ('cao-bang', 'Cao Bằng', 'North'),
        ('thua-thien-hue', 'Thừa Thiên Huế', 'Central'),
        ('da-nang', 'Đà Nẵng', 'Central'),
        ('nha-trang', 'Nha Trang', 'Central'),
        ('gia-lai', 'Gia Lai', 'Central Highlands'),
        ('ho-chi-minh-city', 'Hồ Chí Minh', 'South')
    ) AS cities(city_key, city_name, region)
), stations AS (
    SELECT station_id, station_name, station_url, latitude, longitude, city_key
    FROM {{ ref('stg_air_quality') }}
    QUALIFY ROW_NUMBER() OVER (PARTITION BY station_id ORDER BY observation_time DESC) = 1
)
SELECT stations.*, cities.city_name, cities.region
FROM stations LEFT JOIN cities USING (city_key)
