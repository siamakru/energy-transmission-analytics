{{ resample_hourly(
    source('entsoe', 'entsoe_crossborder_flows'),
    ts_col='timestamp',
    value_cols=['flow_mw'],
    group_cols=['from_zone', 'to_zone']
) }}
