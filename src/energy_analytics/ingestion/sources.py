from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable

import pandas as pd
from entsoe import EntsoePandasClient
from entsoe.exceptions import NoMatchingDataError

from energy_analytics.config import API_TOKEN, COUNTRY_CODE

NEIGHBOURS = ["FR", "NL", "AT", "CH", "CZ", "PL", "DK_1", "DK_2", "SE_4", "BE"]


@dataclass
class Dataset:
    fetch: Callable[[pd.Timestamp, pd.Timestamp], pd.DataFrame]
    table: str
    primary_key: list[str]


def _client() -> EntsoePandasClient:
    if not API_TOKEN:
        raise ValueError("ENTSOE_API_TOKEN not found. Check your .env file.")
    return EntsoePandasClient(api_key=API_TOKEN)


def _finish(df: pd.DataFrame) -> pd.DataFrame:
    df["country_code"] = COUNTRY_CODE
    df["ingested_at"] = datetime.now(timezone.utc)
    return df


def fetch_day_ahead_prices(start, end) -> pd.DataFrame:
    prices = _client().query_day_ahead_prices(COUNTRY_CODE, start=start, end=end)
    df = prices.reset_index()
    df.columns = ["timestamp", "price_eur_mwh"]
    return _finish(df)


def fetch_load(start, end) -> pd.DataFrame:
    raw = _client().query_load_and_forecast(COUNTRY_CODE, start=start, end=end)
    raw.index.name = "timestamp"
    df = raw.reset_index().rename(columns={
        "Forecasted Load": "forecast_load_mw",
        "Actual Load": "actual_load_mw",
    })
    return _finish(df)


def fetch_generation(start, end) -> pd.DataFrame:
    raw = _client().query_generation(COUNTRY_CODE, start=start, end=end)
    raw.index.name = "timestamp"
    raw.columns.names = ["psr_type", "direction"]
    df_long = raw.stack(["psr_type", "direction"]).rename("value_mw").reset_index()
    return _finish(df_long)


def fetch_installed_capacity(start, end) -> pd.DataFrame:
    raw = _client().query_installed_generation_capacity(COUNTRY_CODE, start=start, end=end)
    raw.index.name = "timestamp"
    df = raw.reset_index().melt(id_vars="timestamp", var_name="psr_type", value_name="capacity_mw")
    df["year"] = pd.to_datetime(df["timestamp"]).dt.year
    return _finish(df[["year", "psr_type", "capacity_mw"]])


def fetch_crossborder_flows(start, end) -> pd.DataFrame:
    client = _client()
    frames = []
    for zone in NEIGHBOURS:
        for src, dst in [(COUNTRY_CODE, zone), (zone, COUNTRY_CODE)]:
            try:
                s = client.query_crossborder_flows(src, dst, start=start, end=end)
            except NoMatchingDataError:
                continue
            df = s.rename("flow_mw").rename_axis("timestamp").reset_index()
            df["from_zone"], df["to_zone"] = src, dst
            frames.append(df)
    if not frames:
        raise NoMatchingDataError
    out = pd.concat(frames, ignore_index=True)
    out["ingested_at"] = datetime.now(timezone.utc)
    return out


DATASETS = {
    "day_ahead_prices": Dataset(fetch_day_ahead_prices, "raw.entsoe_day_ahead_prices", ["timestamp", "country_code"]),
    "load_and_forecast": Dataset(fetch_load, "raw.entsoe_load", ["timestamp", "country_code"]),
    "generation": Dataset(fetch_generation, "raw.entsoe_generation", ["timestamp", "country_code"]),
    "installed_capacity": Dataset(fetch_installed_capacity, "raw.entsoe_installed_capacity", ["year", "psr_type", "country_code"]),
    "crossborder_flows": Dataset(fetch_crossborder_flows, "raw.entsoe_crossborder_flows", ["timestamp", "from_zone", "to_zone"]),
}