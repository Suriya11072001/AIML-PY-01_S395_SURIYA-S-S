# CLINIC NO-SHOW REPORTER
## A Python Tool for Daily Appointment Statistics

**Assignment:** AIML-PY-O1  
**Client:** VitaCare Clinics  
**Course:**  AIML  
**Student:** Suriya S S  
**Project Level:** Advanced

---

## 1. Project Overview

Clinic No-Show Reporter is a Python-based data analysis tool developed for VitaCare Clinics. The purpose of this project is to analyse medical appointment records and identify patterns associated with patients missing their scheduled appointments.

The project uses the Medical Appointment No-Shows dataset containing approximately 110,000 appointment records from Brazil (2016).

The application reads appointment data, performs data validation, calculates no-show statistics and generates reports in TXT, CSV and JSON formats.

## 2. Business Problem

VitaCare Clinics experiences appointment no-shows, where patients book appointments but do not attend them.

When patients miss appointments without cancellation, valuable appointment slots remain unused. This can affect clinic operations, patient service and resource planning.

Clinic managers need regular information about:
- Overall appointment no-show rates.
- Neighbourhoods with higher no-show rates.
- Differences between SMS-received and SMS-not-received appointments.
- No-show patterns by weekday and patient age group.
- The relationship between waiting time and no-shows.
- Patients who repeatedly miss appointments.

## 3. Project Objectives

The main objectives are:

1. Analyse the overall appointment no-show rate.
2. Identify the 10 neighbourhoods with the highest no-show rates, considering neighbourhoods with at least 500 appointments.
3. Compare no-show rates between patients who received SMS reminders and those who did not.
4. Analyse no-show rates by weekday and age group.
5. Understand how waiting time relates to appointment no-shows.
6. Identify patients who missed more than one appointment.
7. Handle invalid records and maintain data quality.
8. Generate readable reports for clinic management.

## 4. Dataset Description

**Dataset:** Medical Appointment No-Shows

**Source:** Kaggle – Medical Appointment No-Shows

https://www.kaggle.com/datasets/joniarroba/noshowappointments

The dataset contains appointment information such as:

- PatientId
- AppointmentID
- Gender
- ScheduledDay
- AppointmentDay
- Age
- Neighbourhood
- Scholarship
- Hypertension
- Diabetes
- Alcoholism
- Handicap
- SMS_received
- No-show

Each row represents one appointment record.

## 5. Tools and Technologies

- Python 3
- CSV module
- JSON module
- datetime module
- os module
- KaggleHub for dataset download
- GitHub for project version control

The analysis and calculations are implemented using Python lists, dictionaries, loops, conditions and functions. Pandas, charts and predictive models are not used.

## 6. Methodology

The project follows these steps:

1. Download the appointment dataset.
2. Read the CSV file using Python.
3. Clean column names and convert data types.
4. Validate records and skip invalid rows.
5. Calculate the six business questions using loops and dictionaries.
6. Generate summary reports in TXT, CSV and JSON formats.
7. Organise the application using separate Python modules.
8. Test important functions using assert statements.

## 7. Analysis and Results

### Q1. What is the overall no-show rate?

- Total appointments: 110,526
- No-show appointments: 22,319
- Attended appointments: 88,207
- Overall no-show rate: **20.19%**

**Finding:** Approximately one in five appointments was missed.

### Q2. Which 10 neighbourhoods have the highest no-show rate?

Only neighbourhoods with at least 500 appointments were considered.

| Neighbourhood | Total | No-shows | Rate |
|---|---:|---:|---:|
| Santos Dumont | 1,276 | 369 | 28.92% |
| Santa Clara | 506 | 134 | 26.48% |
| Itararé | 3,514 | 923 | 26.27% |
| Jesus de Nazareth | 2,853 | 696 | 24.40% |
| Ilha do Príncipe | 2,266 | 532 | 23.48% |
| Caratoíra | 2,565 | 591 | 23.04% |
| Andorinhas | 2,262 | 521 | 23.03% |
| Praia do Suá | 1,288 | 294 | 22.83% |
| Gurigica | 2,018 | 456 | 22.60% |
| Bento Ferreira | 858 | 193 | 22.49% |

**Finding:** Santos Dumont recorded the highest no-show rate among the qualifying neighbourhoods.

### Q3. Does receiving an SMS change the no-show rate?

| SMS Status | Total | No-shows | Rate |
|---|---:|---:|---:|
| SMS Received | 35,482 | 9,784 | 27.57% |
| SMS Not Received | 75,044 | 12,535 | 16.70% |

**Finding:** The observed no-show rate was higher in the SMS-received group. This is an association and does not prove that SMS reminders increase no-shows.

### Q4. How does the no-show rate change by weekday and age band?

**Weekday analysis**

| Weekday | No-show Rate |
|---|---:|
| Monday | 20.65% |
| Tuesday | 20.09% |
| Wednesday | 19.69% |
| Thursday | 19.35% |
| Friday | 21.23% |
| Saturday | 23.08% |

**Finding:** Friday had the highest no-show rate among the main weekdays. Saturday had only 39 appointments, so its percentage should be interpreted cautiously.

**Age-band analysis**

| Age Band | No-show Rate |
|---|---:|
| 0–12 | 20.47% |
| 13–25 | 25.68% |
| 26–45 | 21.96% |
| 46–65 | 17.11% |
| 66+ | 15.53% |

**Finding:** Patients aged 13–25 had the highest no-show rate, while patients aged 66 and above had the lowest.

### Q5. How does waiting time relate to no-shows?

| Waiting Period | Total | No-shows | Rate |
|---|---:|---:|---:|
| Same Day | 38,562 | 1,792 | 4.65% |
| 1–7 Days | 32,190 | 7,777 | 24.16% |
| 8–30 Days | 29,396 | 9,325 | 31.72% |
| Above 30 Days | 10,378 | 3,425 | 33.00% |

**Finding:** No-show rates increased as the waiting period became longer. Same-day appointments had the lowest no-show rate.

### Q6. How many patients missed more than one appointment?

- Patients with more than one no-show: **3,226**
- Repeat no-show appointments: **7,882**

**Finding:** A group of patients repeatedly missed appointments. Identifying these patients can help clinics consider additional follow-up and appointment confirmation.

## 8. Data Quality and Validation

The following data-quality checks and corrections were identified:

| Check | Result |
|---|---|
| Original records | 110,527 |
| Valid records | 110,526 |
| Invalid records skipped | 1 |
| Unusual ages above 100 | 7 |
| Negative age | 1 record |
| Column spelling correction | Hipertension → Hypertension |
| Column spelling correction | Handcap → Handicap |

The unusual ages above 100 were retained for analysis and identified for review.

Waiting days were calculated using the date portion of AppointmentDay minus ScheduledDay, ignoring time as required by the assignment.

## 9. Business Recommendations

Based on the analysis, the following actions are recommended for VitaCare Clinics:

1. **Long waiting periods:** Send appointment reminders and request confirmation for appointments booked more than seven days in advance.

2. **High no-show neighbourhoods:** Investigate possible transport, accessibility and scheduling barriers in neighbourhoods with higher no-show rates, particularly Santos Dumont.

3. **Younger patients:** Evaluate targeted reminders and convenient appointment scheduling for the 13–25 age group.

4. **SMS follow-up:** Investigate why the SMS-received group has a higher observed no-show rate. Review reminder timing, delivery and patient response rather than assuming SMS is the cause.

5. **Repeat no-show patients:** Consider additional appointment confirmation and follow-up for patients with repeated missed appointments.

6. **Same-day scheduling:** Evaluate whether suitable same-day appointment slots can help reduce unused appointment capacity.

## 10. Project Limitations

- The dataset contains neighbourhood information but does not provide a separate clinic ID or clinic name.
- Therefore, the neighbourhood analysis is not a verified comparison between individual clinic branches.
- The data represents appointments from Brazil in 2016 and may not reflect current clinic behaviour.
- The SMS comparison shows association, not causation.
- The analysis is descriptive and does not predict future no-shows.

## 11. Project Deliverables

| Deliverable | File |
|---|---|
| Main application | main.py |
| Data loading and cleaning | clinic_reporter/data_loader.py |
| Business analysis | clinic_reporter/analysis.py |
| Report generation and classes | clinic_reporter/report.py |
| Automated tests | clinic_reporter/tests.py |
| Text report | summary.txt |
| Neighbourhood report | worst_neighbourhoods.csv |
| KPI report | kpis.json |
| Project documentation | README.md |

Generated reports are saved in a date-based folder inside the reports directory.

## 12. Conclusion

The Clinic No-Show Reporter successfully analyses medical appointment records and answers all six business questions using plain Python.

The analysis identifies an overall no-show rate of 20.19% and highlights differences across neighbourhoods, SMS status, weekdays, age groups and waiting periods. It also identifies patients who repeatedly missed appointments.

The findings provide useful information for clinic managers to investigate appointment attendance patterns and develop better reminder and follow-up processes.

The project demonstrates how Python programming can be used to transform raw appointment records into meaningful business information.
