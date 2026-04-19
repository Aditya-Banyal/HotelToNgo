import pandas as pd          # this is lib used to handle the dataset 
from sklearn.ensemble import RandomForestRegressor   # this is ml algo for prediction 
from sklearn.preprocessing import LabelEncoder       # this will convert text into numbers 
import joblib                # this will save our trained model for future use 

# Load dataset
df = pd.read_excel("../data/food_dataset.xlsx")     # this is loading our dataset for training pourpose 


df = df.drop(columns=[
    "restaurant_id",
    "date",
    "weather_condition",
    "actual_customers"
])

# Rename columns (for consistency)
df = df.rename(columns={
    "avg_daily_customers": "avg_customers",
    "historical_waste_avg_kg": "historical_waste",
    "surplus_plates": "surplus"
})

# Remove missing values
df = df.dropna()

# Encode categorical column
le_type = LabelEncoder()
df["restaurant_type"] = le_type.fit_transform(df["restaurant_type"])

# Features and target
X = df.drop("surplus", axis=1)
y = df["surplus"]

# Train model
model = RandomForestRegressor(n_estimators=100)
model.fit(X, y)

# Save model + encoder
joblib.dump(model, "surplus_model.pkl")
joblib.dump(le_type, "le_type.pkl")

print("✅ Model trained successfully")
print("Model score:", model.score(X, y))