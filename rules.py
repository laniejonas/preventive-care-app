def build_patient_profile(age, sex, conditions, smoking_history, concerns):
    return {
        "age": age,
        "sex": sex,
        "conditions": conditions,
        "smoking_history": smoking_history,
        "concerns": concerns.strip(),
    }


def evaluate_preventative_rules(profile):
    checklist = {
        "Cancer prevention": [],
        "Vaccinations": [],
        "Bone health": [],
        "Cardiovascular health": [],
        "General wellness": [],
    }

    if profile["age"] >= 65:
        checklist["Vaccinations"].append(
            "Ask your clinician about age-appropriate seasonal and routine vaccines."
        )
        checklist["Bone health"].append(
            "Discuss bone density screening and daily calcium and vitamin D habits."
        )
        checklist["Cardiovascular health"].append(
            "Review blood pressure, cholesterol, and heart health risk factors together."
        )

    if profile["smoking_history"] != "Never":
        checklist["Cardiovascular health"].append(
            "Bring up smoking history so your doctor can evaluate heart and lung screenings."
        )

    if profile["concerns"]:
        checklist["General wellness"].append(
            f"Note your personal question or concern to raise: {profile['concerns']}"
        )

    return checklist
