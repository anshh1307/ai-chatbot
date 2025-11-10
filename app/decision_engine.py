def diagnose(intent, symptoms):
    if intent == "report_symptoms":
        if "fever" in symptoms:
            return "You may be experiencing a viral infection. Stay hydrated and monitor symptoms."
        if "headache" in symptoms:
            return "Try drinking water and resting. If severe, consult a doctor."
        return "I received your symptoms, but I need more details."

    return "I'm not sure I understand. Could you please describe your symptoms again?"
