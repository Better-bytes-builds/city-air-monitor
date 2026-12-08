"""
Phase 1: fetch current weather + air quality for a few cities and save the
raw JSON to disk.

Uses only Python's standard library, so there is nothing to install.
Both APIs are from Open-Meteo and need no API key.

Run it from the project root:
    python ingest/ingest.py
"""

import json                      # read/write JSON text
import urllib.parse              # build URLs with query parameters safely
import urllib.request            # make HTTP requests
from datetime import datetime, timezone
from pathlib import Path         # work with folders and files

# ---------------------------------------------------------------------------
# Configuration: the cities we track (name -> latitude, longitude)
# ---------------------------------------------------------------------------
CITIES = {
    "toronto": {"lat": 43.6532, "lon": -79.3832},
    "new_york": {"lat": 40.7128, "lon": -74.0060},
    "mumbai": {"lat": 19.0760, "lon": 72.8777},
}

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

# Which measurements we ask each API for.
WEATHER_FIELDS = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "precipitation",
]
AIR_QUALITY_FIELDS = [
    "us_aqi",
    "pm2_5",
    "pm10",
    "nitrogen_dioxide",
    "ozone",
    "carbon_monoxide",
]

# Raw files go here. This folder is in .gitignore, so it is never committed.
RAW_DIR = Path("data/raw")


def fetch_json(base_url, params):
    """Call an API and return its response as a Python dictionary."""
    url = base_url + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_city(name, coords):
    """Get weather and air quality for one city and combine them."""
    weather = fetch_json(
        WEATHER_URL,
        {
            "latitude": coords["lat"],
            "longitude": coords["lon"],
            "current": ",".join(WEATHER_FIELDS),
            "timezone": "UTC",
        },
    )
    air = fetch_json(
        AIR_QUALITY_URL,
        {
            "latitude": coords["lat"],
            "longitude": coords["lon"],
            "current": ",".join(AIR_QUALITY_FIELDS),
            "timezone": "UTC",
        },
    )
    return {
        "city": name,
        "latitude": coords["lat"],
        "longitude": coords["lon"],
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "weather": weather.get("current", {}),
        "air_quality": air.get("current", {}),
    }


def save_raw(record):
    """Save one city's record as a JSON file, partitioned by date and city.

    Example path:
        data/raw/date=2026-12-07/city=toronto/reading_141500.json
    The date=/city= naming is how S3 and many data tools partition data,
    so we start with the same layout now.
    """
    now = datetime.now(timezone.utc)
    folder = RAW_DIR / f"date={now:%Y-%m-%d}" / f"city={record['city']}"
    folder.mkdir(parents=True, exist_ok=True)   # create folders if missing
    path = folder / f"reading_{now:%H%M%S}.json"
    path.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return path


def main():
    for name, coords in CITIES.items():
        try:
            record = fetch_city(name, coords)
            path = save_raw(record)
            print(f"OK    {name:<9} -> {path}")
        except Exception as error:       # one failing city should not stop the rest
            print(f"FAIL  {name:<9} -> {error}")


if __name__ == "__main__":
    main()
