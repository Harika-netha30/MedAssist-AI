import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("data/symptoms_dataset.csv")

# Separate input features and target
X = data.drop("Disease", axis=1)
y = data["Disease"]

# Create the ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "models/disease_model.pkl")

print("Model trained successfully!")