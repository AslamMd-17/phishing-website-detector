import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Load dataset
df = pd.read_csv("dataset/phishing.csv")

# Remove Domain column (string)
X = df.drop(columns=["Domain", "Label"])

# Target
y = df["Label"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Results
print("="*40)
print("Accuracy")
print("="*40)

print(f"{accuracy_score(y_test,predictions)*100:.2f}%")

print("\nConfusion Matrix")
print(confusion_matrix(y_test,predictions))

print("\nClassification Report")
print(classification_report(y_test,predictions))

# Save Model
joblib.dump(model,"models/phishing_model.pkl")

print("\nModel Saved!")