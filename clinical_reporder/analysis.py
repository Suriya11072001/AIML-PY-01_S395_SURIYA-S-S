
# ==================================================
# ANALYSIS MODULE
# Q1 TO Q6
# ==================================================


from datetime import datetime


# HELPER FUNCTION 1: CALCULATE NO-SHOW RATE
def calculate_rate(total, no_show):

    if total == 0:
        return 0

    return round((no_show / total) * 100, 2)


# HELPER FUNCTION 2: AGE GROUP
def age_band(age):

    if age <= 12:
        return "0-12"
    elif age <= 25:
        return "13-25"
    elif age <= 45:
        return "26-45"
    elif age <= 65:
        return "46-65"
    else:
        return "66+"


# HELPER FUNCTION 3: WAITING TIME GROUP
def waiting_band(days):

    if days == 0:
        return "Same Day"
    elif days <= 7:
        return "1-7 Days"
    elif days <= 30:
        return "8-30 Days"
    else:
        return "Above 30 Days"


# MAIN ANALYSIS FUNCTION
def analyze_appointments(appointments):

    results = {}

    # Q1: OVERALL NO-SHOW ANALYSIS
    total = len(appointments)
    no_show = 0

    for row in appointments:
        if row["No-show"] == "Yes":
            no_show += 1

    attended = total - no_show

    results["q1"] = {
        "total": total,
        "no_show": no_show,
        "attended": attended,
        "rate": calculate_rate(total, no_show)
    }


    # Q2: TOP 10 NEIGHBOURHOODS
    neighbourhood_data = {}

    for row in appointments:

        neighbourhood = row["Neighbourhood"]

        if neighbourhood not in neighbourhood_data:
            neighbourhood_data[neighbourhood] = {
                "total": 0,
                "no_show": 0
            }

        neighbourhood_data[neighbourhood]["total"] += 1

        if row["No-show"] == "Yes":
            neighbourhood_data[neighbourhood]["no_show"] += 1

    for name, data in neighbourhood_data.items():

        data["rate"] = calculate_rate(
            data["total"],
            data["no_show"]
        )

        data["neighbourhood"] = name

    top_neighbourhoods = [
        data for data in neighbourhood_data.values()
        if data["total"] >= 500
    ]

    top_neighbourhoods.sort(
        key=lambda x: x["rate"],
        reverse=True
    )

    results["q2"] = top_neighbourhoods[:10]
    results["neighbourhood_data"] = neighbourhood_data


    # Q3: SMS COMPARISON
    sms_data = {
        "Received": {"total": 0, "no_show": 0},
        "Not Received": {"total": 0, "no_show": 0}
    }

    for row in appointments:

        category = (
            "Received"
            if row["SMS_received"] == 1
            else "Not Received"
        )

        sms_data[category]["total"] += 1

        if row["No-show"] == "Yes":
            sms_data[category]["no_show"] += 1

    # Calculate SMS no-show rates
    for category, data in sms_data.items():

        data["rate"] = calculate_rate(
            data["total"],
            data["no_show"]
        )

    results["q3"] = sms_data


    # Q4: WEEKDAY AND AGE BAND ANALYSIS
    weekday_data = {}
    age_data = {}

    for row in appointments:

        appointment_date = datetime.strptime(
            row["AppointmentDay"][:10],
            "%Y-%m-%d"
        )

        day = appointment_date.strftime("%A")

        # WEEKDAY ANALYSIS
        if day not in weekday_data:
            weekday_data[day] = {
                "total": 0,
                "no_show": 0
            }

        weekday_data[day]["total"] += 1

        if row["No-show"] == "Yes":
            weekday_data[day]["no_show"] += 1

        # AGE BAND ANALYSIS
        band = age_band(row["Age"])

        if band not in age_data:
            age_data[band] = {
                "total": 0,
                "no_show": 0
            }

        age_data[band]["total"] += 1

        if row["No-show"] == "Yes":
            age_data[band]["no_show"] += 1

    # Calculate weekday rates
    for day, data in weekday_data.items():

        data["rate"] = calculate_rate(
            data["total"],
            data["no_show"]
        )

    # Calculate age-band rates
    for band, data in age_data.items():

        data["rate"] = calculate_rate(
            data["total"],
            data["no_show"]
        )

    results["q4_weekday"] = weekday_data
    results["q4_age"] = age_data


    # Q5: WAITING TIME ANALYSIS
    waiting_data = {}

    for row in appointments:

        scheduled_date = datetime.strptime(
            row["ScheduledDay"][:10],
            "%Y-%m-%d"
        )

        appointment_date = datetime.strptime(
            row["AppointmentDay"][:10],
            "%Y-%m-%d"
        )

        waiting_days = (
            appointment_date - scheduled_date
        ).days

        band = waiting_band(waiting_days)

        if band not in waiting_data:
            waiting_data[band] = {
                "total": 0,
                "no_show": 0
            }

        waiting_data[band]["total"] += 1

        if row["No-show"] == "Yes":
            waiting_data[band]["no_show"] += 1

    # Calculate waiting-time rates
    for band, data in waiting_data.items():

        data["rate"] = calculate_rate(
            data["total"],
            data["no_show"]
        )

    results["q5"] = waiting_data


    # Q6: REPEAT NO-SHOW PATIENTS
    patient_data = {}

    for row in appointments:

        if row["No-show"] == "Yes":

            patient_id = row["PatientId"]

            if patient_id not in patient_data:
                patient_data[patient_id] = 0

            patient_data[patient_id] += 1

    repeat_patients = {
        patient_id: count
        for patient_id, count in patient_data.items()
        if count > 1
    }

    results["q6"] = {
        "repeat_patient_count": len(repeat_patients),
        "repeat_no_show_appointments": sum(
            repeat_patients.values()
        ),
        "patients": repeat_patients
    }

    return results
