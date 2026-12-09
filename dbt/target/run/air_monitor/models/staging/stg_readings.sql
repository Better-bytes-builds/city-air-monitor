
  create view "airmonitor"."analytics"."stg_readings__dbt_tmp"
    
    
  as (
    -- One row per city per reading, with the JSON flattened into typed columns
select
    id                                                     as reading_id,
    city,
    fetched_at_utc,
    (payload->'weather'->>'time')::timestamp               as observed_at_utc,
    (payload->'weather'->>'temperature_2m')::numeric       as temperature_c,
    (payload->'weather'->>'relative_humidity_2m')::numeric as humidity_pct,
    (payload->'weather'->>'wind_speed_10m')::numeric       as wind_speed_kmh,
    (payload->'weather'->>'precipitation')::numeric        as precipitation_mm,
    round((payload->'air_quality'->>'us_aqi')::numeric)::int as us_aqi,
    (payload->'air_quality'->>'pm2_5')::numeric            as pm2_5,
    (payload->'air_quality'->>'pm10')::numeric             as pm10,
    (payload->'air_quality'->>'nitrogen_dioxide')::numeric as no2,
    (payload->'air_quality'->>'ozone')::numeric            as ozone,
    (payload->'air_quality'->>'carbon_monoxide')::numeric  as co
from "airmonitor"."raw"."readings"
  );