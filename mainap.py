
# ==================================================
# CLINIC NO-SHOW REPORTER
# MAIN APPLICATION
# ==================================================

from clinical_reporder.data_loader import (
    download_dataset,
    load_appointments,
    clean_appointments
)

from clinical_reporder.analysis import analyze_appointments

from clinical_reporder.report import (
    AppointmentReport,
    SingleClinicReport,
    save_reports
)

from clinical_reporder.test import run_tests


# STEP 1: Download dataset using KaggleHub
dataset_path = download_dataset()


# STEP 2: Load and clean dataset
appointments = load_appointments(dataset_path)

cleaned_appointments = clean_appointments(appointments)


# STEP 3: Perform Q1 to Q6 analysis
results = analyze_appointments(cleaned_appointments)


# STEP 4: Display overall report
report = AppointmentReport(cleaned_appointments, results)

report.overall_summary()

# Q2: TOP 10 NEIGHBOURHOODS
print("\n--- Q2: TOP 10 NEIGHBOURHOODS ---")
for item in results["q2"]:
    print(
        item["neighbourhood"],
        "| Total:", item["total"],
        "| No-show:", item["no_show"],
        "| Rate:", item["rate"], "%"
    )

# Q3: SMS COMPARISON
print("\n--- Q3: SMS COMPARISON ---")
for category, data in results["q3"].items():
    print(
        category,
        "| Total:", data["total"],
        "| No-show:", data["no_show"],
        "| Rate:", data["rate"], "%"
    )

# Q4: WEEKDAY ANALYSIS
print("\n--- Q4: NO-SHOW RATE BY WEEKDAY ---")
for day, data in results["q4_weekday"].items():
    print(
        day,
        "| Total:", data["total"],
        "| No-show:", data["no_show"],
        "| Rate:", data["rate"], "%"
    )

# Q4: AGE BAND ANALYSIS
print("\n--- Q4: NO-SHOW RATE BY AGE BAND ---")
for band, data in results["q4_age"].items():
    print(
        band,
        "| Total:", data["total"],
        "| No-show:", data["no_show"],
        "| Rate:", data["rate"], "%"
    )

# Q5: WAITING TIME ANALYSIS
print("\n--- Q5: NO-SHOW RATE BY WAITING TIME ---")
for band, data in results["q5"].items():
    print(
        band,
        "| Total:", data["total"],
        "| No-show:", data["no_show"],
        "| Rate:", data["rate"], "%"
    )



# STEP 5: Display Q6
print("\n--- Q6: REPEAT NO-SHOW PATIENTS ---")

print(
    "Patients with more than one no-show:",
    results["q6"]["repeat_patient_count"]
)

print(
    "Total repeat no-show appointments:",
    results["q6"]["repeat_no_show_appointments"]
)


# STEP 6: Single-clinic subclass
clinic_report = SingleClinicReport(
    cleaned_appointments,
    results,
    "VistaCare Clinic"
)

clinic_report.clinic_summary()


# STEP 7: Neighbourhood selection
selected_neighbourhood = input(
    "\nEnter neighbourhood name: "
)

report.neighbourhood_summary(selected_neighbourhood)


# STEP 8: Save date-based reports
save_reports(results)


# STEP 9: Run assert-based tests
run_tests()


print("\nClinic No-Show Reporter completed successfully!")
