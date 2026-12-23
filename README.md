# Clinic No-Show Reporter: A Python Tool for Daily Appointment Statistics

## 1. Project Information

| Details | Description |
|---|---|
| Project ID | AIML-PY-O1 |
| Project Name | Clinic No-Show Reporter |
| Client | VitaCare Clinics |
| Student Name | Suriya S S |
| Student Code | S395 |
| Course | Full Stack Analytics – Data Analytics – AIML – Python Programming |
| Project Level | Advanced |
| Programming Language | Python 3 |

## 2. Project Overview

Clinic No-Show Reporter is a Python-based application developed to analyse medical appointment records and identify patterns associated with patients missing their scheduled appointments.

The project uses the Medical Appointment No-Shows dataset from Kaggle, containing approximately 110,000 appointment records from Brazil (2016).

The application reads appointment data, performs data cleaning and validation, calculates no-show statistics and generates reports in TXT, CSV and JSON formats.

## 3. Business Problem

VitaCare Clinics experiences appointment no-shows, where patients book appointments but do not attend them.

Missed appointments result in unused appointment slots and affect clinic operations and patient services.

The project helps clinic managers understand appointment attendance patterns and identify patient groups and neighbourhoods with higher no-show rates.

## 4. Project Objectives

- Calculate the overall appointment no-show rate.
- Identify the 10 neighbourhoods with the highest no-show rates.
- Compare no-show rates based on SMS reminders.
- Analyse no-show rates by weekday and age group.
- Understand the relationship between waiting time and no-shows.
- Identify patients who missed more than one appointment.
- Perform data cleaning and validation.
- Generate readable reports for management.

## 5. Dataset Information

**Dataset:** Medical Appointment No-Shows

**Source:** Kaggle

https://www.kaggle.com/datasets/joniarroba/noshowappointments

**Dataset file:** `KaggleV2-May-2016.csv`

Important columns include:

- PatientId
- AppointmentID
- Gender
- ScheduledDay
- AppointmentDay
- Age
- Neighbourhood
- Scholarship
- Hipertension
- Diabetes
- Alcoholism
- Handcap
- SMS_received
- No-show

## 6. Tools and Technologies

- Python 3
- CSV module
- JSON module
- datetime module
- os module
- KaggleHub
- GitHub

**Programming concepts used:**

- Variables and data types
- Lists and dictionaries
- Loops and conditional statements
- Functions
- Object-Oriented Programming
- Exception handling
- File handling
- Assert-based testing

**External dependency:**

KaggleHub is used to download the dataset.

Install it using:

```bash
pip install kagglehub
```

The remaining data processing and analysis use Python's built-in modules.

## 7. Business Questions and Analysis

### Core Level

**Q1. What is the overall no-show rate?**

Calculated the total appointments, attended appointments, no-show appointments and overall no-show percentage.

**Q2. Which 10 neighbourhoods have the highest no-show rate?**

Identified the top 10 neighbourhoods with the highest no-show rates, considering neighbourhoods with at least 500 appointments.

**Q3. Does receiving an SMS change the no-show rate?**

Compared appointment no-show rates between patients who received SMS reminders and those who did not.

### Standard Level

**Q4. How does the no-show rate change by weekday and age band?**

Analysed no-show rates by weekday and the following age groups:

- 0–12
- 13–25
- 26–45
- 46–65
- 66+

**Q5. How does waiting time relate to no-shows?**

Grouped appointments based on waiting time:

- Same Day
- 1–7 Days
- 8–30 Days
- Above 30 Days

### Advanced Level

**Q6. How many patients missed more than one appointment?**

Identified patients with more than one missed appointment using PatientId.

## 8. Key Analysis Results

| Metric | Result |
|---|---:|
| Original appointments | 110,527 |
| Valid appointments | 110,526 |
| Invalid rows skipped | 1 |
| Total no-shows | 22,319 |
| Total attended | 88,207 |
| Overall no-show rate | 20.19% |
| Patients with more than one no-show | 3,226 |
| Repeat no-show appointments | 7,882 |

**Important findings:**

- Santos Dumont recorded the highest no-show rate among qualifying neighbourhoods (28.92%).
- The SMS-received group had a 27.57% no-show rate, compared with 16.70% for the group without SMS.
- The 13–25 age group had the highest no-show rate (25.68%).
- Waiting periods above 30 days had the highest no-show rate (33.00%).
- Same-day appointments had the lowest no-show rate (4.65%).

These are observed associations and do not establish causation.

## 9. Data Quality and Validation

The project includes the following data-quality checks and corrections:

- Identified and skipped one record with negative age.
- Identified seven unusual age values above 100 for review.
- Corrected the column name `Hipertension` to `Hypertension`.
- Corrected the column name `Handcap` to `Handicap`.
- Converted required columns into appropriate data types.
- Calculated waiting days using date-only values, ignoring time.
- Counted invalid rows during data loading.

Unusual ages above 100 were retained and reported rather than automatically deleted.

## 10. Project Structure

```text
clinic-no-show-reporter/
│
├── README.md
├── PROJECT_REPORT.md
├── main.py
│
├── clinic_reporter/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── analysis.py
│   ├── report.py
│   └── tests.py
│
└── reports/
    └── YYYY-MM-DD/
        ├── summary.txt
        ├── worst_neighbourhoods.csv
        └── kpis.json
```

### File descriptions

| File | Purpose |
|---|---|
| main.py | Main application execution |
| data_loader.py | Dataset download, loading and cleaning |
| analysis.py | Q1–Q6 analysis |
| report.py | Classes, exception handling and report generation |
| tests.py | Three assert-based tests |
| summary.txt | Overall analysis report |
| worst_neighbourhoods.csv | Top 10 neighbourhood results |
| kpis.json | Key performance indicators |
| PROJECT_REPORT.md | Detailed business documentation |

## 11. How to Run the Project

**Step 1:** Install Python 3.

**Step 2:** Install KaggleHub.

```bash
pip install kagglehub
```

**Step 3:** Open the project folder in VS Code.

**Step 4:** Run the main application.

```bash
python main.py
```

**Step 5:** Enter a neighbourhood when prompted to view its individual summary.

**Step 6:** Check the generated reports in the date-based `reports` folder.

## 12. Testing

Three assert-based tests are implemented to validate:

1. Age-band classification.
2. Waiting-time classification.
3. No-show rate calculation.

**Test result:** All three tests passed successfully.

## 13. Business Recommendations

- Investigate neighbourhoods with higher no-show rates.
- Consider additional reminders for appointments with longer waiting periods.
- Evaluate targeted follow-up for younger patients.
- Investigate SMS delivery and reminder effectiveness.
- Consider additional confirmation for patients with repeated no-shows.
- Evaluate suitable same-day appointment availability.

## 14. Project Limitations

- The dataset contains neighbourhood information but does not provide a separate clinic identifier.
- Neighbourhood analysis should not be interpreted as a verified comparison of individual clinic branches.
- The dataset represents appointments from Brazil in 2016.
- SMS comparisons show association, not causation.
- The project performs descriptive analysis and does not predict future no-shows.

## 15. Conclusion

The Clinic No-Show Reporter successfully analyses medical appointment records using plain Python and answers all six business questions.

It identifies important patterns related to neighbourhood, SMS reminders, weekdays, age groups, waiting periods and repeat no-show patients.

The generated reports provide useful information for VitaCare Clinics to investigate attendance patterns and improve appointment follow-up processes.

## 16. Additional Documentation

Refer to `PROJECT_REPORT.md` for the complete project documentation, detailed analysis, findings, data-quality information and business recommendations.
