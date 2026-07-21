-- load raw data into data warehouse 
-- In this example, the data warehouse will be PostgreSQL
Create table raw.raw_hospital_readmissions (
    facility_id text,
    facility_name text,
    state text,
    measure_name text,
    start_date text,
    end_date text,
    number_of_discharges text,
    excess_readmission_ratio text,
    predicted_readmission_rate text,
    expected_readmission_rate text,
    number_of_readmissions text,
    footnote text
);
