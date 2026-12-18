
# ==================================================
# REPORT MODULE
# ==================================================

import csv
import json
import os

from datetime import datetime
from .analysis import calculate_rate


# Custom exception
class EmptyAppointmentError(Exception):
    pass


# Parent class
class AppointmentReport:

    def __init__(self, appointments, results):

        self.appointments = appointments
        self.results = results

    # Overall appointment summary
    def overall_summary(self):

        try:

            if not self.appointments:
                raise EmptyAppointmentError(
                    "No appointment records available!"
                )

            data = self.results["q1"]

            print("\n--- APPOINTMENT REPORT ---")
            print("Total Appointments:", data["total"])
            print("No-shows:", data["no_show"])
            print("Attended:", data["attended"])
            print("No-show Rate:", data["rate"], "%")

        except EmptyAppointmentError as error:

            print("Custom Error:", error)

        finally:

            print("Appointment report execution completed.")

    # Neighbourhood summary
    def neighbourhood_summary(self, selected_neighbourhood):

        neighbourhood_data = self.results["neighbourhood_data"]

        selected = selected_neighbourhood.strip().lower()

        for name, data in neighbourhood_data.items():

            if name.strip().lower() == selected:

                attended = data["total"] - data["no_show"]

                rate = calculate_rate(
                    data["total"],
                    data["no_show"]
                )

                print("\n--- NEIGHBOURHOOD SUMMARY ---")
                print("Neighbourhood:", name)
                print("Total Appointments:", data["total"])
                print("No-shows:", data["no_show"])
                print("Attended:", attended)
                print("No-show Rate:", rate, "%")

                return

        print("Neighbourhood not found!")


# Child class
class SingleClinicReport(AppointmentReport):

    def __init__(self, appointments, results, clinic_name):

        super().__init__(appointments, results)

        self.clinic_name = clinic_name

    def clinic_summary(self):

        print("\n--- SINGLE CLINIC REPORT ---")

        print("Clinic Name:", self.clinic_name)

        self.overall_summary()


# ==================================================
# SAVE REPORTS IN DATE-BASED FOLDER
# ==================================================

def save_reports(results):

    today = datetime.now().strftime("%Y-%m-%d")

    project_folder = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    report_folder = os.path.join(
        project_folder,
        "reports",
        today
    )

    os.makedirs(report_folder, exist_ok=True)

    # Save summary.txt
    summary_path = os.path.join(
        report_folder,
        "summary.txt"
    )

    with open(
        summary_path,
        "w",
        encoding="utf-8"
    ) as file:

        q1 = results["q1"]

        file.write("--- Q1: OVERALL NO-SHOW ANALYSIS ---\n")

        file.write(
            f"Total Appointments: {q1['total']}\n"
        )

        file.write(
            f"No-shows: {q1['no_show']}\n"
        )

        file.write(
            f"Attended: {q1['attended']}\n"
        )

        file.write(
            f"No-show Rate: {q1['rate']}%\n\n"
        )

        # Q2
        file.write("--- Q2: TOP 10 NEIGHBOURHOODS ---\n")

        for item in results["q2"]:

            file.write(
                f"{item['neighbourhood']} | "
                f"Total: {item['total']} | "
                f"No-show: {item['no_show']} | "
                f"Rate: {item['rate']}%\n"
            )

        # Q3
        file.write("\n--- Q3: SMS ANALYSIS ---\n")

        for category, data in results["q3"].items():

            file.write(
                f"{category} | "
                f"Total: {data['total']} | "
                f"No-show: {data['no_show']} | "
                f"Rate: {calculate_rate(data['total'], data['no_show'])}%\n"
            )

        # Q4 weekday
        file.write("\n--- Q4: WEEKDAY ANALYSIS ---\n")

        for category, data in results["q4_weekday"].items():

            file.write(
                f"{category} | "
                f"Total: {data['total']} | "
                f"No-show: {data['no_show']} | "
                f"Rate: {calculate_rate(data['total'], data['no_show'])}%\n"
            )

        # Q4 age
        file.write("\n--- Q4: AGE GROUP ANALYSIS ---\n")

        for category, data in results["q4_age"].items():

            file.write(
                f"{category} | "
                f"Total: {data['total']} | "
                f"No-show: {data['no_show']} | "
                f"Rate: {calculate_rate(data['total'], data['no_show'])}%\n"
            )

        # Q5
        file.write("\n--- Q5: WAITING TIME ANALYSIS ---\n")

        for category, data in results["q5"].items():

            file.write(
                f"{category} | "
                f"Total: {data['total']} | "
                f"No-show: {data['no_show']} | "
                f"Rate: {calculate_rate(data['total'], data['no_show'])}%\n"
            )

        # Q6
        file.write("\n--- Q6: REPEAT NO-SHOW PATIENTS ---\n")

        file.write(
            f"Patients with more than one no-show: "
            f"{results['q6']['repeat_patient_count']}\n"
        )

        file.write(
            f"Total repeat no-show appointments: "
            f"{results['q6']['repeat_no_show_appointments']}\n"
        )

    # Save worst_neighbourhoods.csv
    csv_path = os.path.join(
        report_folder,
        "worst_neighbourhoods.csv"
    )

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "Neighbourhood",
            "Total Appointments",
            "No-shows",
            "No-show Rate"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for item in results["q2"]:

            writer.writerow({
                "Neighbourhood": item["neighbourhood"],
                "Total Appointments": item["total"],
                "No-shows": item["no_show"],
                "No-show Rate": item["rate"]
            })

    # Save kpis.json
    kpis = {
        "total_appointments": results["q1"]["total"],
        "total_no_shows": results["q1"]["no_show"],
        "total_attended": results["q1"]["attended"],
        "no_show_rate": results["q1"]["rate"],

        "attendance_rate": calculate_rate(
            results["q1"]["total"],
            results["q1"]["attended"]
        ),

        "repeat_no_show_patients":
            results["q6"]["repeat_patient_count"]
    }

    json_path = os.path.join(
        report_folder,
        "kpis.json"
    )

    with open(
        json_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(kpis, file, indent=4)

    print("\n--- REPORT FILES SAVED ---")

    print("Report folder:", report_folder)
    print("summary.txt created")
    print("worst_neighbourhoods.csv created")
    print("kpis.json created")

    return report_folder
