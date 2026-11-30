{{ resample_hourly(
    source('entsoe', 'entsoe_day_ahead_prices'),
    ts_col='timestamp',
    value_cols=['price_eur_mwh'],
    group_cols=['country_code']
) }}