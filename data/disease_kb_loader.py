import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent

def load_disease_data():
    csv_path = DATA_DIR / "disease_kb.csv"

    df = pd.read_csv(csv_path)
    diseases = []
    for _, row in df.iterrows():
        diseases.append({
            "code": str(row["disease_code"]).strip(),
            "name": str(row["name"]).strip(),
            "symptoms": [s.strip().lower() for s in str(row["symptoms_common"]).split(",")],
            "red_flags": [s.strip().lower() for s in str(row["symptoms_red_flags"]).split(",")],
            "prevention": str(row["prevention"]).strip(),
            "home_care": str(row["home_care"]).strip(),
            "when_to_visit": str(row["when_to_visit_doctor"]).strip(),
            "do_not_do": str(row["do_not_do"]).strip(),
            "explanation": str(row["explanation_easy"]).strip(),
            "priority": int(row["priority_level"]),
            "symptom_signature": [s.strip().lower() for s in str(row["symptom_signature"]).split(",")],
        })

    return diseases

DISEASE_KB = load_disease_data()
