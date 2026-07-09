# medline-healthcare-database-analytics-resit

Student email: 21597670@student.uwl.ac.uk  
Module: Databases and Analytics  
Case study: MedLine Community Healthcare and Appointment Services

## Repository Name

Recommended repository name:

```text
medline-healthcare-database-analytics-resit
```

This name is clear because it identifies the case study, the database/analytics focus, and the resit work.

## Project Summary

This project analyses the MedLine Community Healthcare and Appointment Services case study using SQL in R, R analytics, Python data processing, and MongoDB.

The case study describes several operational problems:

1. Long appointment waiting times.
2. Repeated appointment cancellations and no-shows.
3. Poor patient communication.
4. Delayed or unclear referral status.
5. Prescription processing and collection delays.
6. Inefficient community nurse visits.
7. Fragmented digital service records.

The notebooks in this repository show how the dataset was loaded, checked, analysed, visualised, and modelled in MongoDB. The output tables and charts are saved separately so the report evidence is easy to find.

## Repository Structure

```text
.
|-- medline_resit_dataset/
|   |-- appointments.csv
|   |-- clinics.csv
|   |-- data_dictionary.csv
|   |-- digital_interactions.csv
|   |-- nurse_visits.csv
|   |-- patient_feedback.csv
|   |-- patient_service_cases.jsonl
|   |-- patients.csv
|   |-- prescriptions.csv
|   |-- referrals.csv
|   `-- staff.csv
|-- mongodb/
|   |-- atlas_import_commands.txt
|   |-- mongodb_atlas_workflow.py
|   `-- mongodb_indexes_and_aggregations.md
|-- notebooks/
|   |-- 01_sql_in_r_analytics.ipynb
|   |-- 02_python_eda_data_processing.ipynb
|   `-- 03_mongodb_atlas_crud_aggregation_indexing.ipynb
|-- output/
|   |-- charts/
|   `-- tables/
|-- tools/
|   `-- create_resit_notebooks.py
|-- README.md
`-- .gitignore
```

## What Is Completed

1. `notebooks/01_sql_in_r_analytics.ipynb`
   - Uses R.
   - Loads the structured CSV files.
   - Creates an in-memory SQLite database.
   - Runs SQL queries inside R.
   - Produces R summary tables and charts.
   - Executed successfully.

2. `notebooks/02_python_eda_data_processing.ipynb`
   - Uses Python, pandas, matplotlib, and seaborn.
   - Loads all CSV files and the JSONL service-case file.
   - Performs data quality checks.
   - Produces EDA tables and charts.
   - Exports outputs into `output/tables/` and `output/charts/`.
   - Executed successfully.

3. `notebooks/03_mongodb_atlas_crud_aggregation_indexing.ipynb`
   - Uses PyMongo-style code.
   - Loads the nested `patient_service_cases.jsonl` file.
   - Demonstrates MongoDB document design.
   - Performs CRUD operations using a temporary demo case.
   - Runs aggregations.
   - Creates indexes.
   - Executed successfully against MongoDB Atlas.
   - Keeps `mongomock` as a fallback if Atlas credentials are not available.

## Dataset Used

The dataset is stored in `medline_resit_dataset/`.

The main files used are:

1. `patients.csv`
   - Patient age, gender, registered clinic, long-term condition, and digital access.

2. `clinics.csv`
   - Clinic name, town, type, capacity, and staff count.

3. `staff.csv`
   - Staff role, weekly hours, clinic allocation, and experience.

4. `appointments.csv`
   - Appointment booking date, appointment date, service type, status, waiting days, duration, and reminder status.

5. `referrals.csv`
   - Referral service, referral status, urgency, and days open.

6. `prescriptions.csv`
   - Prescription request date, processed date, collection date, medication group, and prescription status.

7. `nurse_visits.csv`
   - Scheduled visit time, delay, visit status, follow-up requirement, and travel distance.

8. `patient_feedback.csv`
   - Patient rating, complaint flag, complaint reason, and response days.

9. `digital_interactions.csv`
   - Flattened digital case events for analysis.

10. `patient_service_cases.jsonl`
   - Nested MongoDB-ready patient service case documents.

## Notebook 1: SQL in R and R Analytics

File:

```text
notebooks/01_sql_in_r_analytics.ipynb
```

This notebook is used for the SQL in R and R analytics part of the assignment.

What the code does:

1. Installs and loads R packages such as `DBI`, `RSQLite`, `dplyr`, `readr`, `ggplot2`, `knitr`, and `lubridate`.
2. Loads the structured CSV files.
3. Creates an in-memory SQLite database.
4. Copies the CSV data into SQLite tables.
5. Runs SQL queries through R.
6. Creates R charts from the SQL outputs.
7. Saves R tables into `output/tables/`.
8. Saves R charts into `output/charts/`.

Important R evidence:

- `output/tables/r_02_clinic_appointment_performance.csv`
  - Shows clinic appointment performance from SQL in R.

- `output/tables/r_03_service_performance.csv`
  - Shows problem rates by appointment service type.

- `output/tables/r_04_feedback_by_status.csv`
  - Shows rating and complaint rate by appointment status.

- `output/tables/r_05_referral_delays.csv`
  - Shows referral delay by target service.

- `output/charts/r_01_clinic_problem_rate.png`
  - Shows the clinic appointment problem rate.

## Notebook 2: Python EDA and Data Processing

File:

```text
notebooks/02_python_eda_data_processing.ipynb
```

This notebook is the main structured-data analysis notebook.

What the code does:

1. Loads all CSV files and the JSONL file.
2. Parses date columns.
3. Creates appointment status flags.
4. Checks data quality.
5. Analyses clinic appointment performance.
6. Analyses service-type problem rates.
7. Analyses patient ratings and complaint patterns.
8. Analyses referral delays.
9. Analyses prescription delays.
10. Analyses nurse visit delays.
11. Analyses staff allocation against appointment demand.
12. Analyses digital interaction case types.
13. Checks that JSONL service case events match the flattened digital interaction data.
14. Exports result tables and charts.

Important Python evidence:

- `output/tables/python_01_data_inventory.csv`
  - Shows every data file loaded into the notebook.

- `output/tables/python_03_data_quality_summary.csv`
  - Shows duplicate checks, join checks, waiting-day issues, future appointments, and feedback-grain caveats.

- `output/tables/python_04_clinic_appointment_performance.csv`
  - Shows clinic performance, including cancellations, no-shows, reschedules, and completion rate.

- `output/tables/python_07_feedback_by_appointment_status.csv`
  - Shows that no-show, rescheduled, and cancelled appointments have lower ratings.

- `output/tables/python_09_referral_delay_by_service.csv`
  - Shows referral delay by target service.

- `output/tables/python_10_prescription_by_clinic.csv`
  - Shows prescription delay by clinic.

- `output/tables/python_12_nurse_visit_by_clinic.csv`
  - Shows nurse visit delay and incomplete visit rates.

- `output/tables/python_14_digital_case_type_summary.csv`
  - Shows open/escalated rates by digital case type.

## Notebook 3: MongoDB CRUD, Aggregations, and Indexing

File:

```text
notebooks/03_mongodb_atlas_crud_aggregation_indexing.ipynb
```

This notebook covers MongoDB document modelling, CRUD, aggregations, indexing, and the optimisation query.

What the code does:

1. Loads `patient_service_cases.jsonl`.
2. Connects to MongoDB Atlas if `MONGODB_URI` is available.
3. Uses local `mongomock` if Atlas credentials are not available.
4. Inserts service case documents into `patient_service_cases`.
5. Explains why service case events are embedded inside each document.
6. Performs CRUD using a temporary demo case.
7. Creates indexes.
8. Runs status-priority aggregation.
9. Runs case-type aggregation.
10. Runs nested event-type aggregation.
11. Finds repeat patient service cases.
12. Saves the optimisation query summary.

Important MongoDB evidence:

- `output/tables/mongodb_01_jsonl_summary.csv`
  - Shows the number of service case documents and nested events.

- `output/tables/mongodb_02_design_notes.csv`
  - Explains the MongoDB document design.

- `output/tables/mongodb_03_crud_summary.csv`
  - Shows that create, read, update, and delete were completed.

- `output/tables/mongodb_04_indexes.csv`
  - Shows the indexes created in the collection.

- `output/tables/mongodb_06_case_type_summary.csv`
  - Shows which service case types have the highest open/escalated rates.

- `output/charts/mongodb_01_open_escalated_cases_by_type.png`
  - Shows MongoDB aggregation output as a chart.

## Main Findings

The analysis found the following:

1. `CL006 Canal Walk Clinic` has the highest appointment problem rate.

2. No-show, rescheduled, and clinic-cancelled appointments have lower average ratings than completed appointments.

3. Cardiology and Community Nursing have the highest open or delayed referral rates.

4. CL005 and CL003 have high delayed prescription rates.

5. CL005 has the highest 15+ minute nurse visit delay rate.

6. Prescription support and appointment issue cases have the highest open/escalated digital case rates.

7. Main IDs and checked joins are reliable, but the report must mention:
   - 81 waiting-day mismatches.
   - 22 future appointment outcomes after 2026-07-09.
   - 65 appointments with multiple feedback records.

## Figures to Use in the Report

### Figure 1: Clinic Problem Rate

File:

```text
output/charts/python_01_clinic_problem_rate.png
```

Use this figure to show that CL006 has the highest appointment problem rate.

![Clinic problem rate](output/charts/python_01_clinic_problem_rate.png)

### Figure 2: Rating by Appointment Status

File:

```text
output/charts/python_04_rating_by_appointment_status.png
```

Use this figure to show that no-show, rescheduled, and cancelled appointments are linked with lower patient ratings.

![Rating by appointment status](output/charts/python_04_rating_by_appointment_status.png)

### Figure 3: Referral Open or Delayed Rate

File:

```text
output/charts/python_05_referral_open_delayed_rate.png
```

Use this figure to show that Cardiology and Community Nursing have high referral delay risk.

![Referral open delayed rate](output/charts/python_05_referral_open_delayed_rate.png)

### Figure 4: Prescription Delay by Clinic

File:

```text
output/charts/python_06_prescription_delay_by_clinic.png
```

Use this figure to explain prescription delay differences between clinics.

![Prescription delay by clinic](output/charts/python_06_prescription_delay_by_clinic.png)

### Figure 5: Nurse Visit Delay by Clinic

File:

```text
output/charts/python_07_nurse_visit_delay_by_clinic.png
```

Use this figure to show that CL005 has the highest 15+ minute nurse visit delay rate.

![Nurse visit delay by clinic](output/charts/python_07_nurse_visit_delay_by_clinic.png)

### Figure 6: Digital Case Open or Escalated Rate

File:

```text
output/charts/python_09_digital_case_open_escalated.png
```

Use this figure to show which digital case types need monitoring.

![Digital case open escalated](output/charts/python_09_digital_case_open_escalated.png)

### Figure 7: MongoDB Open or Escalated Cases

File:

```text
output/charts/mongodb_01_open_escalated_cases_by_type.png
```

Use this figure in the MongoDB section to show that the document collection supports operational aggregation.

![MongoDB open escalated cases](output/charts/mongodb_01_open_escalated_cases_by_type.png)

## Tables to Use in the Report

Use these tables as screenshots or copied summary tables:

1. Dataset inventory
   - File: `output/tables/python_01_data_inventory.csv`
   - Purpose: proves all datasets were loaded.

2. Data quality summary
   - File: `output/tables/python_03_data_quality_summary.csv`
   - Purpose: shows the main data caveats.

3. SQL in R clinic performance
   - File: `output/tables/r_02_clinic_appointment_performance.csv`
   - Purpose: proves SQL in R was used for clinic analysis.

4. Python clinic appointment performance
   - File: `output/tables/python_04_clinic_appointment_performance.csv`
   - Purpose: shows the main clinic performance finding.

5. Feedback by appointment status
   - File: `output/tables/python_07_feedback_by_appointment_status.csv`
   - Purpose: shows how appointment outcomes affect ratings and complaints.

6. Referral delay by service
   - File: `output/tables/python_09_referral_delay_by_service.csv`
   - Purpose: supports the referral delay finding.

7. Prescription delay by clinic
   - File: `output/tables/python_10_prescription_by_clinic.csv`
   - Purpose: supports the prescription delay finding.

8. Nurse visit delay by clinic
   - File: `output/tables/python_12_nurse_visit_by_clinic.csv`
   - Purpose: supports the nurse scheduling finding.

9. MongoDB CRUD summary
   - File: `output/tables/mongodb_03_crud_summary.csv`
   - Purpose: proves CRUD operations were demonstrated.

10. MongoDB indexes
    - File: `output/tables/mongodb_04_indexes.csv`
    - Purpose: proves indexes were created.

11. MongoDB case-type summary
    - File: `output/tables/mongodb_06_case_type_summary.csv`
    - Purpose: supports the MongoDB aggregation finding.

## MongoDB Atlas Credentials

MongoDB credentials should not be written inside the notebook or README.

Use an environment variable instead:

```powershell
$env:MONGODB_URI="mongodb+srv://USERNAME:PASSWORD@CLUSTER_URL/"
```

Then rerun:

```text
notebooks/03_mongodb_atlas_crud_aggregation_indexing.ipynb
```

When the environment variable exists, the notebook will use MongoDB Atlas. Without it, the notebook uses local `mongomock`.

## MongoDB Indexes Used

The MongoDB notebook creates these indexes:

```javascript
db.patient_service_cases.createIndex({ case_id: 1 }, { unique: true, name: "idx_case_id_unique" })
db.patient_service_cases.createIndex({ patient_id: 1 }, { name: "idx_patient_id" })
db.patient_service_cases.createIndex({ case_status: 1, priority: 1 }, { name: "idx_status_priority" })
db.patient_service_cases.createIndex({ opened_date: 1 }, { name: "idx_opened_date" })
db.patient_service_cases.createIndex({ "events.event_type": 1 }, { name: "idx_event_type" })
```

The most important operational index is `idx_status_priority` because it supports queries for open high-priority cases.

## MongoDB Explain Plan Evidence

The MongoDB notebook has been executed against Atlas using the `MONGODB_URI` environment variable. The optimisation query used was:

```javascript
db.patient_service_cases.find(
  { case_status: "Open", priority: "High" },
  { _id: 0, case_id: 1, patient_id: 1, case_type: 1, priority: 1, case_status: 1 }
).explain("executionStats")
```

The generated output is saved in:

```text
output/tables/mongodb_09_optimisation_summary.csv
```

The captured Atlas explain-plan evidence shows:

1. Matching documents: `12`
2. Sample returned: `10`
3. Expected index: `idx_status_priority`
4. Total documents examined: `12`
5. Total keys examined: `12`
6. Execution time: `0 ms`
7. Winning plan includes `IXSCAN` on `idx_status_priority`

For the report, include a screenshot from either the notebook output or Atlas/Compass showing:

1. `totalDocsExamined`
2. `totalKeysExamined`
3. `executionTimeMillis`
4. Whether the query uses `IXSCAN` instead of `COLLSCAN`

This proves query optimisation using the real MongoDB Atlas database.

## Demo Instructions

### Python demo

Open:

```text
notebooks/02_python_eda_data_processing.ipynb
```

Show these parts:

1. Loading all CSV and JSONL files.
2. Data quality summary.
3. Clinic appointment performance.
4. Feedback by appointment status.
5. One or two generated charts.

Important code to explain:

```python
appointments["waiting_day_mismatch"] = (
    appointments["waiting_days"] != appointments["recalculated_waiting_days"]
)
```

This shows that the data was checked before the findings were reported.

### R demo

Open:

```text
notebooks/01_sql_in_r_analytics.ipynb
```

Show these parts:

1. CSV files loaded in R.
2. SQLite database connection.
3. SQL query for clinic performance.
4. R chart for clinic problem rate.

Important code to explain:

```r
clinic_performance <- dbGetQuery(con, clinic_sql)
```

This proves that SQL was executed inside R.

### MongoDB demo

Open:

```text
notebooks/03_mongodb_atlas_crud_aggregation_indexing.ipynb
```

Show these parts:

1. JSONL document structure.
2. MongoDB design notes.
3. CRUD summary.
4. Index table.
5. Case-type aggregation.
6. Atlas explain plan output showing `IXSCAN` and execution statistics.

Important code to explain:

```python
collection.create_index(
    [("case_status", ASCENDING), ("priority", ASCENDING)],
    name="idx_status_priority"
)
```

This index supports operational queries for open high-priority cases.

## Setup Instructions

### Python

```powershell
python -m pip install pandas numpy matplotlib seaborn plotly pymongo mongomock duckdb nbformat nbclient ipykernel dnspython
python -m ipykernel install --user --name python3 --display-name "Python 3"
```

Run:

```text
notebooks/02_python_eda_data_processing.ipynb
notebooks/03_mongodb_atlas_crud_aggregation_indexing.ipynb
```

### R

```r
install.packages(c("IRkernel", "DBI", "RSQLite", "dplyr", "readr", "ggplot2", "knitr", "scales", "lubridate"))
IRkernel::installspec(user = TRUE)
```

Run:

```text
notebooks/01_sql_in_r_analytics.ipynb
```

## Credential Handling

Do not commit:

1. MongoDB passwords.
2. `.env` files.
3. Atlas URI strings.
4. Screenshots that show credentials.
5. Private keys or certificate files.

The `.gitignore` file already excludes common credential and temporary files.

## References

1. `Resit -Databases and Analytics Assignment 2025-26 S2-with Partners.pdf`
2. `Case Study Resit DBA 2025-26.pdf`
3. `medline_resit_dataset/README.txt`
4. `medline_resit_dataset/data_dictionary.csv`
