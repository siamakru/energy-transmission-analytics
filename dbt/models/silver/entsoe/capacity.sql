select
    year,
    country_code,
    psr_type,
    avg(capacity_mw) as capacity_mw
from {{ source('entsoe', 'entsoe_installed_capacity') }}
group by year, country_code, psr_type
