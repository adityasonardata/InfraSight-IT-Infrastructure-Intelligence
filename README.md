# InfraSight: IT Infrastructure Intelligence

**Status: Reproducible portfolio demo using synthetic sample data.** This repository does **not** represent a deployed production system or a completed Power BI report.

## Business problem
Connect incident records, infrastructure inventory (CMDB), and change history to analyze operational reliability, resolution time, SLA performance, and incidents occurring within 72 hours after changes. Temporal proximity does not establish causation.

## Stack
Python / pandas, CSV, optional PostgreSQL schema, Power BI build guide, pytest, GitHub Actions.

## Run locally
```bash
python -m venv .venv
# Activate the environment for your OS
pip install -r requirements.txt
python -m src.pipeline
pytest -q
```
Output: `data/processed/incident_mart.csv`.

## Data provenance
All rows in `data/sample` are **synthetically generated** for this portfolio demonstration. Do not describe them as real incidents, confidential company data, or public API records. SLA thresholds (P1 4h, P2 8h, P3 24h, P4 72h) are illustrative, not an organization's policy.

## Dashboard
See [Power BI build instructions](docs/POWER_BI_BUILD.md). The included [dashboard mockup](dashboard/mockups/command_center.png) is an illustrative preview generated outside Power BI, **not an authentic Power BI screenshot**.

## Project structure
- `data/sample`: synthetic incidents, CMDB, changes
- `src/pipeline.py`: cleaning, enrichment, SLA, 72-hour change-window join
- `sql/schema.sql`: optional relational table definition
- `tests`: validation tests
- `dashboard/mockups`: preview only
- `docs`: report build steps

## Limitations / next steps
No live API ingestion, incremental load, database ingestion implementation, published Power BI report, or validated change causality is claimed. These are possible extensions.
