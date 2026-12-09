
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select us_aqi
from "airmonitor"."analytics"."stg_readings"
where us_aqi is null



  
  
      
    ) dbt_internal_test