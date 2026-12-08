# City Air Quality and Weather Monitor

A learning project: collect hourly weather and air quality for Toronto,
New York and Mumbai, then model it and visualize it.

## Planned architecture

Open-Meteo APIs -> Python ingest (Docker, Kubernetes CronJob)
-> AWS S3 (raw JSON) -> Informatica IICS -> Azure SQL / Postgres
-> dbt models -> Power BI dashboard

## Repo layout

```
ingest/    Python ingestion script (phase 1)
dbt/       dbt project (phase 4)
k8s/       Kubernetes manifests (phase 6)
docs/      notes and diagrams
data/      raw files, git-ignored
```

## Phase 1: run the ingest script

Requires Python 3.9+. No packages to install.

```
python ingest/ingest.py
```

Each run writes one JSON file per city under
`data/raw/date=YYYY-MM-DD/city=<name>/`.

## Phases

- [ ] 1. Ingest script and git repo
- [ ] 2. Dockerize
- [ ] 3. Land in S3 and load to database (Python first, then IICS)
- [ ] 4. dbt models and tests
- [ ] 5. Power BI dashboard
- [ ] 6. Kubernetes CronJob and GitHub Actions CI
- [ ] 7. Optional: graph (Neo4j) and vector search
