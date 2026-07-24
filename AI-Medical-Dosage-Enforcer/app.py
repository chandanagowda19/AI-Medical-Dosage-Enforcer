from flask import Flask, render_template, request
from ai_helper import get_ai_recommendation

app = Flask(__name__)

# Drug Database
drug_database = {

    "Paracetamol": {
        "dose_per_kg": 15,
        "max_dose": 1000,
        "advice": "Give every 6 hours if required."
    },

    "Cetirizine": {
        "dose_per_kg": 0.25,
        "max_dose": 10,
        "advice": "Give once daily for allergy."
    },

    "Zinc Syrup": {
        "dose_per_kg": 1,
        "max_dose": 20,
        "advice": "Usually given once daily as advised by the doctor."
    },

    "Vitamin C Syrup": {
        "dose_per_kg": 5,
        "max_dose": 100,
        "advice": "Use as directed by the doctor."
    },

    "Calcium Syrup": {
        "dose_per_kg": 10,
        "max_dose": 500,
        "advice": "Supports healthy bone growth."
    },

    "Iron Syrup": {
        "dose_per_kg": 3,
        "max_dose": 60,
        "advice": "Take after food for better tolerance."
    }

}


@app.route("/")
def home():
    return render_template("index.html", drugs=drug_database.keys())


@app.route("/calculate", methods=["POST"])
def calculate():

    # Patient Details
    name = request.form["name"].strip()
    age = int(request.form["age"])
    weight = float(request.form["weight"])
    drug = request.form["drug"]

    # Validation
    if age < 0:
        return "<h2>❌ Age cannot be negative.</h2>"

    if weight <= 0:
        return "<h2>❌ Weight must be greater than 0.</h2>"

    # Age Group
    if age < 1:
        age_group = "Infant"
    elif age <= 12:
        age_group = "Child"
    elif age <= 18:
        age_group = "Adolescent"
    else:
        age_group = "Adult"

    # Dose Calculation
    dose = weight * drug_database[drug]["dose_per_kg"]

    # Safety Check
    if dose > drug_database[drug]["max_dose"]:
        dose = drug_database[drug]["max_dose"]
        warning = "⚠ Maximum Dose Reached"
    else:
        warning = "✅ Safe Dose"

    # Doctor Recommendation
    recommendation = (
        f"The recommended dose of {drug} for {name} is "
        f"{dose:.2f} mg. "
        + drug_database[drug]["advice"]
    )

    # AI Recommendation
    try:
        ai_text = get_ai_recommendation(drug, age, weight, dose)
    except Exception:
        ai_text = (
            "AI recommendation is currently unavailable. "
            "Please check your internet connection."
        )

    # Result Page
    return render_template(
        "result.html",
        name=name,
        age=age,
        age_group=age_group,
        weight=weight,
        drug=drug,
        dose=round(dose, 2),
        warning=warning,
        recommendation=recommendation,
        ai_text=ai_text
    )


if __name__ == "__main__":
    app.run(debug=True)