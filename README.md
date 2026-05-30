# Employee Attendance Analytics

## Project Overview

This project is an end-to-end PySpark ETL pipeline built to process employee attendance data and generate analytical reports.

The pipeline follows a modular architecture and demonstrates common Data Engineering concepts such as data ingestion, validation, transformation, optimization, and aggregation.

---

## Features

- Schema-based data ingestion
- Logging framework
- Data quality validation
- Duplicate record removal
- Broadcast join optimization
- Employee-attendance enrichment
- Department-level analytics
- Attendance percentage calculation
- Employee ranking using Window Functions

---

## Project Structure

employee-attendance-analytics/

├── config/

├── data/

│ ├── raw/

│ └── processed/

├── logs/

├── output/

├── src/

│ ├── aggregation.py

│ ├── ingestion.py

│ ├── logger.py

│ ├── main.py

│ ├── optimization.py

│ ├── transformation.py

│ ├── utils.py

│ └── validation.py

├── requirements.txt

└── README.md

---

## Technologies Used

- Python
- PySpark
- Git
- GitHub

---

## Pipeline Flow

Attendance CSV
↓
Ingestion
↓
Validation
↓
Transformation
↓
Optimization
↓
Aggregation
↓
Output Reports

---

## Reports Generated

- Department Summary
- Attendance Percentage
- Top Employees by Department
- Invalid Employee Mappings

---

## Run Project

```bash
python -m src.main