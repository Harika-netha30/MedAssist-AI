import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load expanded dataset
data = pd.read_csv("symptoms_dataset.csv")

# Separate input features and target
X = data.drop("Disease", axis=1)
y = data["Disease"]

# Create the ML model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "models/disease_model.pkl")

print("Model trained successfully!")
print("Training rows:", len(data))
print("Number of symptoms:", len(X.columns))
print("Number of conditions:", y.nunique())
print("\nConditions:")
print(y.value_counts())