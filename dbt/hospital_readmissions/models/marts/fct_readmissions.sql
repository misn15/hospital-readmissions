select facility_id,
       measure_name,
       start_date,
       number_of_discharges,
       footnote,
       excess_readmission_ratio,
       predicted_readmission_rate,
       expected_readmission_rate,
       number_of_readmissions
from {{ ref('stg_readmissions') }}            