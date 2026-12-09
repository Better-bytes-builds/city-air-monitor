
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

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



  
  
      
    ) dbt_internal_test