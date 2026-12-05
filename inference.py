import pandas as pd
import joblib
import os

# Load trained model
model = joblib.load("model.pkl")

# Input and output paths
input_file = "/input/data/cicd_build_test_data.csv"
output_dir = "/output"

os.makedirs(output_dir, exist_ok=True)

# Load test data
data = pd.read_csv(input_file)

# Input features (exclude build_id and build_status)
features = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors"
]

# Predict build status
predictions = model.predict(data[features])

# Save predictions
result = pd.DataFrame({
    "build_id": data["build_id"],
    "predicted_build_status": predictions
})

result.to_csv(f"{output_dir}/predictions.csv", index=False)

print("Predictions generated successfully!")
print(result.head())
