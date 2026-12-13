import re

import pandas as pd


def prepare(raw):
    profile = raw.apply(lambda column: column.str.strip().replace(["", "-", "#NAME?"], pd.NA))
    station = pd.to_numeric(profile["Station ID"], errors="coerce")
    station = station.where(station.mod(1).eq(0)).astype("Int64")

    def parse_time(value, offset):
        if pd.isna(value):
            return pd.NaT
        if re.search(r"(Z|[+-]\d{2}:\d{2})$", value):
            text = value
        elif pd.notna(offset) and re.fullmatch(r"[+-]\d{2}:\d{2}", offset):
            text = value + offset
        else:
            return pd.NaT
        return pd.to_datetime(text, utc=True, errors="coerce")

    times = pd.to_datetime(
        [parse_time(value, offset) for value, offset in zip(profile["Data Time S"], profile["Data Time Tz"])],
        utc=True,
        errors="coerce",
    )
    return profile.assign(_station_id=station, _observation_time=times)


def remediate(prepared):
    keys = ["_station_id", "_observation_time"]
    valid = prepared[keys].notna().all(axis=1)
    candidates = prepared.loc[valid].copy()
    candidates["_aqi_numeric"] = pd.to_numeric(
        candidates["AQI index"].str.replace(",", "", regex=False), errors="coerce"
    )
    conflicting = candidates.groupby(keys)["_aqi_numeric"].transform("nunique").gt(1)
    non_conflicting = candidates.loc[~conflicting].copy()
    non_conflicting["_has_aqi"] = non_conflicting["_aqi_numeric"].notna()
    cleaned = (
        non_conflicting.sort_values("_has_aqi", ascending=False, kind="stable")
        .drop_duplicates(subset=keys)
        .sort_index()
        .drop(columns=["_aqi_numeric", "_has_aqi"])
    )
    counts = {
        "Unusable observation key": int((~valid).sum()),
        "Conflicting AQI values": int(conflicting.sum()),
        "Redundant observation": len(non_conflicting) - len(cleaned),
    }
    if len(prepared) != len(cleaned) + sum(counts.values()):
        raise ValueError("Remediation record counts do not reconcile")
    return cleaned, counts
