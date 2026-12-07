# Changelog


## [Unreleased]

### Added
- Add cronjob and Macbook system power managment.
- Add `TODO.md` list to track TODO tasks.
- Add generation data to `source.py`.
- Add ingestion functions for generation capacity and cross-border flows.
- Add macro for hourly resampling.
- Add entose silvar layer models.
- Add `packages.yml` to install dbt packages.
- Add `_entsoe.yml` to document and define test for silver models.
- Add `dbt_test.yml` to schedual the github worflow.
- Configure CI to ingest data and build dbt models in MotherDuck.

### Changed
- Change the single hourly price ingestion to multiple dataset ingestion e.g. load, solar, wind.
- Change `README.md` file to document runnning dbt commands.

## [0.1.0] - 2026-11-26

### Added
- Add 'CHANGELOG.md' file to document and track changes in markdown format.

### Changed
- Change the repo structure for better development lifecycle


