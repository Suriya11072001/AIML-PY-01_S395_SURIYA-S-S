# Clinic No-Show Reporter

## Project Overview
Clinic No-Show Reporter is a Python-based project that analyzes medical appointment data to understand patient attendance and missed appointments.

The project uses the Medical Appointment No-Shows dataset from Kaggle, containing approximately 110,000 appointment records from Brazil.

## Objectives
- Calculate the overall patient no-show rate.
- Identify neighbourhoods with high no-show rates.
- Compare attendance based on SMS reminders.
- Generate business reports and KPI summaries.

## Technologies Used
- Python
- CSV module
- JSON module
- Datetime module
- KaggleHub

## Core Analysis

### Q1: Overall No-Show Analysis
- Total Appointments: 110,526
- No-shows: 22,319
- Attended: 88,207
- No-show Rate: 20.19%

### Q2: Top Neighbourhoods
SANTOS DUMONT recorded the highest no-show rate among neighbourhoods with at least 500 appointments, at 28.92%.

### Q3: SMS Reminder Analysis
- SMS Received: 27.57% no-show rate.
- SMS Not Received: 16.70% no-show rate.

The results show an association between SMS status and no-show rates, not proof of causation.

## Generated Reports
- `summary.txt` – Overall analysis and key findings.
- `worst_neighbourhoods.csv` – Top 10 neighbourhoods.
- `kpis.json` – Key performance indicators.

## Data Cleaning
- Converted numeric columns into appropriate data types.
- Removed one invalid record with a negative age.
- Identified seven unusual age values above 100.
- Corrected column names for Hypertension and Handicap.

## Conclusion
The analysis helps identify patterns in missed medical appointments and provides useful information for clinic management to improve appointment attendance.