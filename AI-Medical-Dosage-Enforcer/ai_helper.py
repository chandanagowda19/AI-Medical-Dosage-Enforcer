def get_ai_recommendation(drug, age, weight, dose):

    recommendations = {

        "Paracetamol":
        f"Paracetamol is used to reduce fever and relieve mild pain. Recommended dose is {dose} mg. Do not exceed the prescribed dose. Consult a doctor if symptoms continue.",

        "Cetirizine":
        f"Cetirizine is used to treat allergy symptoms such as sneezing, itching and runny nose. Recommended dose is {dose} mg. Use only as advised by a doctor.",

        "Zinc Syrup":
        f"Zinc Syrup is used to treat zinc deficiency and is commonly given during diarrhea in children. Recommended dose is {dose} mg. Use only as advised by a doctor.",

        "Vitamin C Syrup":
        f"Vitamin C Syrup helps improve immunity and treat vitamin C deficiency. Recommended dose is {dose} mg. Use as directed by the doctor.",

        "Calcium Syrup":
        f"Calcium Syrup supports healthy bone growth and helps maintain strong bones. Recommended dose is {dose} mg.",

        "Iron Syrup":
        f"Iron Syrup is used to treat iron deficiency (anemia). Recommended dose is {dose} mg. It is usually taken after food."

    }

    return recommendations.get(drug, "No AI recommendation available.")