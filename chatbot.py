from bert_model import extract_symptoms
from disease_model import predict_disease
from medical_advice import get_advice

user_sessions = {}

def get_bot_response(user_id, message):
    message = message.lower()

    if user_id not in user_sessions:
        user_sessions[user_id] = {"symptoms": [], "step": 0}

    session = user_sessions[user_id]

    # STEP 1
    if session["step"] == 0:
        symptoms = extract_symptoms(message)
        session["symptoms"].extend(symptoms)
        session["step"] = 1

        if not symptoms:
            return "⚠️ Please mention valid symptoms like fever, headache, stomach pain."

        return f"🤖 I understand you have {', '.join(symptoms)}. How long have you had these symptoms?"

    # STEP 2
    elif session["step"] == 1:
        session["duration"] = message
        session["step"] = 2

        if "stomach pain" in session["symptoms"]:
            return "Do you also have nausea, vomiting, or diarrhea?"

        elif "fever" in session["symptoms"] or "high fever" in session["symptoms"]:
            return "Do you also have headache, sweating, or body pain?"

        elif "breathing" in session["symptoms"]:
            return "Do you also have wheezing or chest tightness?"

        elif "headache" in session["symptoms"]:
            return "Do you feel dizziness or sensitivity to light?"

        else:
            return "Do you have any other symptoms?"

    # STEP 3
    elif session["step"] == 2:
        more_symptoms = extract_symptoms(message)
        session["symptoms"].extend(more_symptoms)

        disease = predict_disease(session["symptoms"])
        advice = get_advice(disease)

        response = f"✅ Based on your symptoms, you may have {disease}.\n\n"

        response += "🛡️ Precautions:\n"
        for p in advice["precautions"]:
            response += f"- {p}\n"

        response += "\n🍎 Diet:\n"
        for d in advice["diet"]:
            response += f"- {d}\n"

        response += "\n💊 Medication:\n"
        for m in advice["medication"]:
            response += f"- {m}\n"

        user_sessions[user_id] = {"symptoms": [], "step": 0}

        return response