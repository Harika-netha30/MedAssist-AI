import pandas as pd
import random

random.seed(42)

symptoms = [
    "Fever",
    "Cough",
    "Headache",
    "Fatigue",
    "Body Pain",
    "Sore Throat",
    "Runny Nose",
    "Sneezing",
    "Nausea",
    "Vomiting",
    "Stomach Pain",
    "Diarrhea",
    "Chills",
    "Dizziness",
    "Loss of Appetite",
    "Chest Pain",
    "Shortness of Breath",
    "Joint Pain",
    "Back Pain",
    "Skin Rash",
    "Eye Pain",
    "Burning Urination",
    "Frequent Urination",
    "Abdominal Pain",
    "Heartburn"
]

disease_patterns = {
    "Flu": [
        "Fever", "Cough", "Headache", "Fatigue", "Body Pain", "Chills"
    ],

    "Common Cold": [
        "Cough", "Runny Nose", "Sneezing", "Sore Throat", "Headache"
    ],

    "Tension Headache": [
        "Headache", "Fatigue", "Dizziness", "Back Pain"
    ],

    "Stomach Infection": [
        "Stomach Pain", "Nausea", "Vomiting", "Diarrhea",
        "Fever", "Loss of Appetite"
    ],

    "Migraine": [
        "Headache", "Nausea", "Dizziness", "Eye Pain", "Fatigue"
    ],

    "Food Poisoning": [
        "Nausea", "Vomiting", "Stomach Pain", "Diarrhea",
        "Fever", "Abdominal Pain"
    ],

    "Gastritis": [
        "Stomach Pain", "Nausea", "Heartburn",
        "Abdominal Pain", "Loss of Appetite"
    ],

    "Acid Reflux": [
        "Heartburn", "Nausea", "Stomach Pain",
        "Abdominal Pain", "Cough"
    ],

    "Sinusitis": [
        "Headache", "Runny Nose", "Sore Throat",
        "Cough", "Eye Pain", "Fever"
    ],

    "Bronchitis": [
        "Cough", "Fatigue", "Fever",
        "Chest Pain", "Shortness of Breath"
    ],

    "Pneumonia": [
        "Fever", "Cough", "Chest Pain",
        "Shortness of Breath", "Fatigue", "Chills"
    ],

    "Tonsillitis": [
        "Sore Throat", "Fever", "Headache",
        "Fatigue", "Cough"
    ],

    "Viral Infection": [
        "Fever", "Fatigue", "Headache",
        "Body Pain", "Chills", "Loss of Appetite"
    ],

    "Allergy": [
        "Sneezing", "Runny Nose", "Cough",
        "Skin Rash", "Eye Pain"
    ],

    "Dehydration": [
        "Fatigue", "Dizziness", "Headache",
        "Nausea", "Loss of Appetite"
    ],

    "Anemia": [
        "Fatigue", "Dizziness", "Headache",
        "Shortness of Breath"
    ],

    "Urinary Tract Infection": [
        "Burning Urination", "Frequent Urination",
        "Abdominal Pain", "Fever", "Fatigue"
    ],

    "Dengue-like Illness": [
        "Fever", "Headache", "Body Pain",
        "Joint Pain", "Fatigue", "Loss of Appetite"
    ],

    "Muscle Strain": [
        "Body Pain", "Back Pain", "Joint Pain", "Fatigue"
    ],

    "Skin Allergy": [
        "Skin Rash", "Fatigue", "Dizziness"
    ],

    "Gastroenteritis": [
        "Nausea", "Vomiting", "Diarrhea",
        "Stomach Pain", "Fever", "Loss of Appetite"
    ]
}


rows = []

for disease, main_symptoms in disease_patterns.items():

    # Generate multiple variations for every disease
    for _ in range(25):

        row = {symptom: 0 for symptom in symptoms}

        # Main symptoms
        for symptom in main_symptoms:
            row[symptom] = 1

        # Randomly remove one symptom sometimes
        if random.random() < 0.6:
            remove = random.choice(main_symptoms)
            row[remove] = 0

        # Occasionally add another symptom
        if random.random() < 0.5:
            extra = random.choice(symptoms)
            row[extra] = 1

        row["Disease"] = disease
        rows.append(row)


df = pd.DataFrame(rows)

df.to_csv("symptoms_dataset.csv", index=False)

print("Expanded dataset created successfully!")
print("Rows:", len(df))
print("Symptoms:", len(symptoms))
print("Conditions:", df["Disease"].nunique())
print("\nConditions:")
print(df["Disease"].value_counts())