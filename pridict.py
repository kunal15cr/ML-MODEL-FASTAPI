import joblib
import numpy as np



pridict_model = joblib.load('model.joblib')



def make_pridiction(data: dict) -> float:
    input_data = np.array([list(data.values())])
    prediction = pridict_model.predict(input_data)
    return prediction[0] 
