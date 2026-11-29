# TODO

## Ingestion (ENTSO-E)
- [x] **Generation** (`feature/ingest-generation`)
  - `query_generation`: flatten multi-level columns to long format (`psr_type`, `value`)
  - Key: `(timestamp, country_code, psr_type)`
- [ ] **Load forecast** (`feature/ingest-load-forecast`)
  - `query_load_forecast`: day-ahead forecast of demand
  - Key: `(timestamp, country_code)`
- [ ] **Wind and solar forecast** (`feature/ingest-wind-solar-forecast`)
  - `query_wind_and_solar_forecast`: flatten to long format like generation
  - Key: `(timestamp, country_code, psr_type)`
- [ ] **Installed generation capacity** (`feature/ingest-installed-capacity`)
  - `query_installed_generation_capacity`: yearly data, so no monthly chunking
  - Key: `(year, country_code, psr_type)`
- [ ] **Cross-border flows** (`feature/ingest-crossborder-flows`)
  - `query_crossborder_flows`: loop over DE_LU neighbours (FR, NL, AT, CH, CZ, PL, DK_1, DK_2, SE_4, BE)
  - Key: `(timestamp, from_zone, to_zone)`
  - Also fetch neighbour day-ahead prices

## Later
- [ ] Month-by-month chunking for backfills
- [ ] dbt staging models for each raw table
- [ ] Pivot generation data to wide table in gold layer - If required