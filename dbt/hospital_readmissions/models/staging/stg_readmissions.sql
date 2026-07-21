select
    cast(facility_id as integer) as facility_id,
    facility_name,
    cast(state as char(2)) as state,
    cast(measure_name as text) as measure_name,

    cast(number_of_discharges as integer) as number_of_discharges,

    case
        when number_of_readmissions = 'Too Few to Report'
            then null
        else cast(number_of_readmissions as integer)
    end as number_of_readmissions,

    
    cast(excess_readmission_ratio as numeric) as excess_readmission_ratio,
    cast(predicted_readmission_rate as numeric) as predicted_readmission_rate,
    cast(expected_readmission_rate as numeric) as expected_readmission_rate,

    cast(start_date as date) as start_date,
    cast(end_date as date) as end_date,

    footnote

from {{ source('raw', 'raw_hospital_readmissions') }}
where number_of_discharges is not null and excess_readmission_ratio is not null and predicted_readmission_rate is not null
and expected_readmission_rate is not null and number_of_readmissions is not null
