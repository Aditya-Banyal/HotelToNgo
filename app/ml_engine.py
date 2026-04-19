# in this we are predicting the outcome based on our saved model in the joblib 

import joblib
import numpy as np

model = joblib.load("ml_models/surplus_model.pkl")     # this is loading our saved model   
le_type = joblib.load("ml_models/le_type.pkl")         # this is loading the encoder that means we gave teh text a number so we need to store the exact num for particular text 

def predict_surplus(data):   # this is the prediction function this is  not the skikit learn 

    rtype = le_type.transform([data["restaurant_type"]])[0]  # this is converting the text into the num 

    features = np.array([[           # in this we are making an array like the user will enter the data and we will keep the data in an aarya 
        data["day_of_week"],
        data["is_weekend"],
        data["is_holiday"],
        data["weather_score"],
        rtype,
        data["avg_customers"],
        data["historical_waste"]
    ]])

    return round(model.predict(features)[0], 2) # this is the scikit learn function 