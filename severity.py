def check_severity(symptoms):
    severe = ["chest pain", "breathing"]

    for s in symptoms:
        if s in severe:
            return True

    return False