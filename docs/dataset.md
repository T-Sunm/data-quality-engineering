# Air quality dataset

## Overview

The [source CSV](../data/historical_air_quality_2021_en.csv) is an English-language historical export of air-quality observations from monitoring stations in Vietnam. It covers observations dated in 2021. The repository identifies it as a Kaggle export; the file does not include a Kaggle dataset page, publisher details, or a collection-method statement.

The CSV contains 3,415 data rows. Of these, 793 lack a station ID or observation time and are excluded during loading. The remaining rows represent 2,622 observations before duplicate station-and-time pairs are consolidated. The loaded measurements contain 2,117 unique station-time records from 23 stations. The source includes 21 columns, including fields that are not loaded into the measurement tables.

## Raw schema and fields

The CSV has a header row. The loader initially reads every column as text, then converts IDs, numeric measurements, coordinates, and timestamps where appropriate. The types below describe the values represented by the source fields and the parsed form used by the loader. A unit is listed only where the file or loader establishes one; otherwise, the source does not specify it.

| CSV field | Parsed type | Meaning | Unit or format |
| --- | --- | --- | --- |
| `Station ID` | Integer | Identifier for the monitoring station | None |
| `AQI index` | Decimal number | Air quality index value reported for the observation | Index points; scale not declared in the CSV |
| `Location` | Text, parsed as two decimal numbers | Station coordinates, latitude followed by longitude | Decimal degrees |
| `Station name` | Text | Name or description of the monitoring station | None |
| `Url` | URL text | Station information page | URL |
| `Dominent pollutant` | Text | Pollutant identified as dominant in the observation | Pollutant label; source header is misspelled |
| `CO` | Decimal number | Carbon monoxide reading | Not specified in the CSV |
| `Dew` | Decimal number | Dew-related reading | Not specified in the CSV |
| `Humidity` | Decimal number | Humidity reading | Not specified in the CSV |
| `NO2` | Decimal number | Nitrogen dioxide reading | Not specified in the CSV |
| `O3` | Decimal number | Ozone reading | Not specified in the CSV |
| `Pressure` | Decimal number | Atmospheric pressure reading | Not specified in the CSV |
| `PM10` | Decimal number | PM10 reading | Not specified in the CSV |
| `PM2.5` | Decimal number | PM2.5 reading | Not specified in the CSV |
| `SO2` | Decimal number | Sulfur dioxide reading | Not specified in the CSV |
| `Temperature` | Decimal number | Temperature reading | Not specified in the CSV |
| `Wind` | Decimal number | Wind reading | Not specified in the CSV |
| `Data Time S` | Timestamp | Observation time | Date and time; some rows include the UTC offset here |
| `Data Time Tz` | Text | UTC offset associated with the observation time | Offset such as `+07:00` |
| `Status` | Text | Status label in the export | Source text; values in the file are `#NAME?` and the loader omits this field |
| `Alert level` | Text or integer-like value | Alert level in the export | Source value; values in the file are `#NAME?` and the loader omits this field |

### Missing and formatted values

The raw export uses `-`, empty cells, and `#NAME?` for values that cannot be parsed as measurements. Numeric values may contain thousands separators, such as `1,009.00`. Coordinates are stored together in `Location`. Most timestamps use `Data Time S` and `Data Time Tz` as separate values, while some include the offset in `Data Time S` itself. These are source-format details, not additional measurements.

## Sample records

The following fields are shown from six consecutive records in the unmodified CSV. Empty cells and `-` are preserved where they occur in the source.

| Station ID | AQI index | Location (latitude, longitude) | Station name | Dominent pollutant | PM2.5 | Data Time S | Data Time Tz |
| --- | ---: | --- | --- | --- | ---: | --- | --- |
| 8767 | 102.00 | `10.782978,106.700711` | Ho Chi Minh City US Consulate | pm25 | 102.00 | `2021-01-21 19:00:00` | `+07:00` |
| 8688 | 221.00 | `21.0811211,105.8180306` | United Nations International School of Hanoi | aqi | - | `2021-01-21 20:00:00` | `+07:00` |
| 8641 | 281.00 | `21.0215063,105.8188748` | Hanoi US Embassy | pm25 | 281.00 | `2021-01-21 20:00:00` | `+07:00` |
| 13012 | 36.00 | `13.998599,107.996482` | Gia Lai/phường Thống Nhất - Pleiku | pm25 | 36.00 | `2021-01-21 20:00:00` | `+07:00` |
| 12488 | 68.00 | `16.46226,107.596351` | Thừa Thiên Huế/83 Hùng Vương | pm25 | 68.00 | `2021-01-21 19:00:00` | `+07:00` |
| 13251 | 217.00 | `21.04975,105.74187` | Hà Nội/UBND P. Minh Khai, Bắc Từ Liêm | pm25 | 217.00 | `2021-01-21 19:00:00` | `+07:00` |

## Source and timing

The repository describes the file as a historical Kaggle export. Station names and URLs in the rows point to monitoring locations listed on AQICN. The CSV does not document the original collection process, the schedule used to gather the observations, or the measurement units for the pollutant and weather fields.

Observation times in the file vary by station and date. They do not establish a regular sampling interval or a fixed daily schedule. The project loads this historical file into PostgreSQL as an initial dataset; subsequent changes in the pipeline are demonstrated through database change capture. No scheduled WAQI API collection is defined by this dataset file.

## Interpretation notes

- `AQI index` is the index value supplied in the export. The CSV does not identify its AQI scale. The pipeline applies category labels in a separate transformation, so those labels should not be treated as metadata supplied by this file.
- Pollutant and weather values can be missing. The source does not provide units in the header or accompanying metadata available in the repository.
- The loader keeps one measurement per station and observation time. It skips rows missing either the station ID or observation time and ignores repeated station-time keys.
- The raw CSV has 23 distinct station IDs. Geographic groupings are inferred separately from station metadata and are not a province field in the CSV.
