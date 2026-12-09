"""
Load raw JSON readings from data/raw/ into Postgres (raw.readings).

The whole JSON record is stored in one JSONB column. dbt will flatten it
into proper columns later (the "ELT" pattern: load first, transform after).
Safe to re-run: files already loaded are skipped.
"""

import json
import os
from pathlib import Path

import psycopg
from psycopg.types.json import Jsonb

RAW_DIR = Path("data/raw")
DSN = os.environ.get(
    "DATABASE_URL",
    "postgresql://airmonitor:localdev@localhost:5432/airmonitor",
)

DDL = """
create schema if not exists raw;

create table if not exists raw.readings (
    id             bigserial primary key,
    source_file    text        not null unique,
    city           text        not null,
    fetched_at_utc timestamptz not null,
    payload        jsonb       not null,
    loaded_at      timestamptz not null default now()
);
"""

INSERT = """
insert into raw.readings (source_file, city, fetched_at_utc, payload)
values (%s, %s, %s, %s)
on conflict (source_file) do nothing
"""


def main():
    files = sorted(RAW_DIR.rglob("reading_*.json"))
    new_rows = 0

    with psycopg.connect(DSN) as conn:   # commits automatically on success
        conn.execute(DDL)
        for path in files:
            record = json.loads(path.read_text(encoding="utf-8"))
            cur = conn.execute(
                INSERT,
                (path.as_posix(), record["city"], record["fetched_at_utc"], Jsonb(record)),
            )
            new_rows += cur.rowcount     # 1 if inserted, 0 if already there

    print(f"Found {len(files)} files, loaded {new_rows} new rows.")


if __name__ == "__main__":
    main()