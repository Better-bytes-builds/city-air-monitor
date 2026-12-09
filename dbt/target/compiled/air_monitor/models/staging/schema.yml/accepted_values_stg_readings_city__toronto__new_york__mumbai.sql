
    
    

with all_values as (

    select
        city as value_field,
        count(*) as n_records

    from "airmonitor"."analytics"."stg_readings"
    group by city

)

select *
from all_values
where value_field not in (
    'toronto','new_york','mumbai'
)


