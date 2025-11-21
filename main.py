# main.py
# Hospital Readmission Prediction Model

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier

from preprocess import preprocess_data
from model_utils import evaluate_model

# ===============================
# 1. Load Data (replace with real EHR dataset)
# ===============================
df = pd.read_csv("data/patient_records.csv")

# Target column
TARGET = "readmitted"

# ===============================
# 2. Preprocess Features
# ===============================
X, y = preprocess_data(df, TARGET)

# ===============================
# 3. Train/Validation Split
# ===============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ===============================
# 4. Build Model
# ===============================
model = GradientBoostingClassifier(
    learning_rate=0.1,
    max_depth=3
)

model.fit(X_train, y_train)

# ===============================
# 5. Evaluate Model
# ===============================
evaluate_model(model, X_test, y_test)

# Save model (optional)
import joblib  # noqa: E402
joblib.dump(model, "models/readmission_model.pkl")

print("\nModel training completed.")
