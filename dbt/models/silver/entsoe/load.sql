{{ resample_hourly(
    source('entsoe', 'entsoe_load'),
    ts_col='timestamp',
    value_cols=['forecast_load_mw', 'actual_load_mw'],
    group_cols=['country_code']
) }}
