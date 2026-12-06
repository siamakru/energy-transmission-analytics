{{ resample_hourly(
    source('entsoe', 'entsoe_generation'),
    ts_col='timestamp',
    value_cols=['value_mw'],
    group_cols=['country_code', 'psr_type', 'direction']
) }}
