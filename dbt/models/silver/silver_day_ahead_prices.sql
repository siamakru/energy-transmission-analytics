select
    timestamp,
    country_code,
    price_eur_mwh,
    ingested_at
from {{ source('entsoe', 'entsoe_day_ahead_prices') }}