select 
    facility_id,
    facility_name,
    state
from {{ ref('stg_readmissions') }}