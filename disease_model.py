def predict_disease(symptoms):
    symptoms = set(symptoms)

    disease_data = {
        "Dengue": ["high fever", "fever", "joint pain", "body pain"],
        "Malaria": ["fever", "sweating", "headache"],
        "Typhoid": ["fever", "stomach pain", "weakness"],
        "COVID-19": ["fever", "loss of taste", "loss of smell"],
        "Flu": ["fever", "cough", "body pain"],
        "Common Cold": ["cold", "runny nose", "sore throat"],
        "Gastritis": ["stomach pain", "nausea", "vomiting"],
        "Food Poisoning": ["vomiting", "diarrhea", "stomach pain"],
        "Asthma": ["breathing", "wheezing"],
        "Migraine": ["headache", "dizziness"],
        "Hypertension": ["high blood pressure"],
        "Diabetes": ["frequent urination", "increased thirst"]
    }

    best_match = "General Infection"
    max_score = 0

    for disease, sym_list in disease_data.items():
        score = len(symptoms.intersection(sym_list))

        # 🔥 IMPORTANT: Minimum 2 symptoms required
        if score >= 2 and score > max_score:
            max_score = score
            best_match = disease

    return best_match