def extract_symptoms(text):
    text = text.lower()

    symptoms_list = [
        "fever", "high fever", "cough", "headache",
        "body pain", "joint pain", "breathing",
        "cold", "runny nose", "sore throat",
        "fatigue", "weakness", "vomiting",
        "nausea", "dizziness", "stomach pain",
        "diarrhea", "sweating",
        "loss of taste", "loss of smell",
        "frequent urination", "increased thirst",
        "high blood pressure", "wheezing"
    ]

    detected = []

    for symptom in symptoms_list:
        if symptom in text:
            detected.append(symptom)

    # Smart mapping
    if "stomach ache" in text:
        detected.append("stomach pain")

    if "body ache" in text:
        detected.append("body pain")

    if "high temperature" in text:
        detected.append("high fever")

    return list(set(detected))