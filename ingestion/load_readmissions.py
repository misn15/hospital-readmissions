import psycopg
import os
from dotenv import load_dotenv
from pathlib import Path
import pandas as pd
import numpy as np

SCHEMA = {
    'Facility Name', 
    'Facility ID', 
    'State', 
    'Measure Name',
    'Number of Discharges', 
    'Footnote', 
    'Excess Readmission Ratio',
    'Predicted Readmission Rate', 
    'Expected Readmission Rate',
    'Number of Readmissions', 
    'Start Date', 
    'End Date'
}

def read_readmissions_csv(file_path):
    df = pd.read_csv(file_path)
    df = df.where(pd.notnull(df), None)
    return df

def load_env():
    script_dir = Path(__file__).resolve().parent
    root_dir = script_dir.parent
    env_path = root_dir / ".env"
    load_dotenv(dotenv_path=env_path)

def connection_string():
    return psycopg.connect(
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        host=os.environ.get("DB_HOST"),
        port=os.environ.get("DB_PORT"),
        dbname=os.environ.get("DB_NAME")
    )

def connect():
    with connection_string() as conn:
        yield conn

def validate_schema(df):
    if set(df.columns) != SCHEMA:
        raise ValueError(f"CSV schema does not match expected schema. Expected: {SCHEMA}, Found: {set(df.columns)}")

def load_raw_data(file, conn: psycopg.Connection):
    df = read_readmissions_csv(file)
    clean = df.drop_duplicates()
    matrix = df.to_numpy(dtype=object)
    cleaned_matrix = np.where(clean.isna(), None, matrix)
    rows = [tuple(x) for x in cleaned_matrix]

    with conn.cursor() as cur:
        cur.executemany("""
            INSERT INTO raw.raw_hospital_readmissions(facility_name, facility_id, state, measure_name, number_of_discharges, footnote, excess_readmission_ratio, predicted_readmission_rate, expected_readmission_rate, number_of_readmissions, start_date, end_date) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT DO NOTHING
        """,
                (rows)
            )

def main():
    load_env()
    with connection_string() as conn:
        load_raw_data("data/raw/FY_2026_Hospital_Readmissions_Reduction_Program_Hospital.csv", conn)
    print("done")

 
if __name__ == "__main__":
    main()