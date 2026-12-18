
# ==================================================
# DATA LOADER MODULE
# KAGGLEHUB DATASET DOWNLOAD
# ==================================================

import kagglehub
import csv
import os


# STEP 1: Download dataset using KaggleHub
def download_dataset():

    path = kagglehub.dataset_download(
        "joniarroba/noshowappointments"
    )

    print("Dataset downloaded successfully!")
    print("Dataset location:", path)

    return path


# STEP 2: Load CSV file
def load_appointments(path):

    appointments = []

    for file_name in os.listdir(path):

        if file_name.endswith(".csv"):

            csv_path = os.path.join(path, file_name)

            with open(
                csv_path, "r", encoding="utf-8-sig"
            ) as file:

                reader = csv.DictReader(file)

                for row in reader:
                    appointments.append(row)

    print("Total appointments loaded:", len(appointments))

    return appointments


# STEP 3: Clean and validate data
def clean_appointments(appointments):

    cleaned_data = []
    invalid_rows = 0

    numeric_columns = [
        "AppointmentID",
        "Age",
        "Scholarship",
        "Hipertension",
        "Diabetes",
        "Alcoholism",
        "Handcap",
        "SMS_received"
    ]

    for row in appointments:

        try:

            for column in numeric_columns:
                row[column] = int(row[column])

            if row["Age"] < 0:
                invalid_rows += 1
                continue

            # Correct column names
            row["Hypertension"] = row.pop("Hipertension")
            row["Handicap"] = row.pop("Handcap")

            cleaned_data.append(row)

        except (ValueError, KeyError, TypeError):
            invalid_rows += 1

    print("\n--- DATA VALIDATION ---")
    print("Original appointments:", len(appointments))
    print("Valid appointments:", len(cleaned_data))
    print("Invalid rows:", invalid_rows)

    return cleaned_data
