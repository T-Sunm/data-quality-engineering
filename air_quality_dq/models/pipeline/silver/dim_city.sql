SELECT *
FROM (VALUES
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
