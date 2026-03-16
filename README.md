# Business Data Cleaning & Reporting Tool

## Project Description

This project is a Python-based tool used to clean raw business data and generate summary reports.
It helps remove duplicate records, handle missing values, and calculate basic statistics such as totals and averages.

## Features

* Import data from CSV and Excel files
* Remove duplicate records
* Handle missing values
* Remove invalid numeric data
* Generate summary metrics
* Export cleaned dataset and report

## Technologies Used

* Python
* Pandas
* CSV / Excel File Handling

## Project Files

* `main.py` – Main program to run the project
* `cleaner.py` – Data cleaning logic
* `report.py` – Summary report generation
* `sample_dataset.csv` – Sample dataset
* `README.md` – Project documentation

## How to Run

1. Install required libraries

pip install pandas openpyxl

2. Run the program

python main.py

3. Enter dataset file path when asked.

## Output

The program generates two files:

* `cleaned_data.csv` – Cleaned dataset
* `summary_report.csv` – Summary report with totals and averages
