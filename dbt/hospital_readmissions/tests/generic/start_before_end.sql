select *
from {{ ref('stg_hospital_readmissions') }}
where start_date > end_date;