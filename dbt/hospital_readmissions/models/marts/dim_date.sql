select start_date,
       end_date
from {{ ref('stg_readmissions') }}