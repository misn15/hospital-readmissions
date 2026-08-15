# Hospital Readmission Analytics

## Goal

Analyze hospital readmission trends

## Tools

- PostgreSQL
- dbt
- Python
- Tableau

### Project Overview

I built an end-to-end data pipeline to transform raw CMS hospital readmission data into an analytics-ready data model and interactive Tableau dashboard.

* **Data Ingestion:** Used Python to extract and load the raw CMS hospital readmission dataset into PostgreSQL.
* **Data Staging & Transformation:** Created a staging layer to standardize column names, clean the data, and ensure each field conformed to the appropriate data type.
* **Data Modeling:** Designed a dimensional data model consisting of fact and dimension tables to organize hospital, measure, and readmission data for efficient analysis.
* **Data Quality:** Used dbt to automate the creation of the transformed tables and implement data quality tests, including checks for null values, valid relationships, and acceptable data ranges.
* **Visualization:** Connected the final data model to Tableau and built an interactive dashboard highlighting hospital readmission patterns and excess readmission rates.

The result is a reproducible pipeline that takes raw healthcare data through ingestion, transformation, modeling, and validation before delivering it to an analytics and visualization layer.


![Healthcare Readmissions Tableau Dashboard](https://github.com/user-attachments/assets/15345584-614d-4ded-9ddc-5f3879513e08)
