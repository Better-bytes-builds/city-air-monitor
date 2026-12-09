
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select reading_id
from "airmonitor"."analytics"."stg_readings"
where reading_id is null



  
  
      
    ) dbt_internal_test