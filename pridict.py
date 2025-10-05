import joblib
import numpy as np
from typing import List


pridict_model = joblib.load('model.joblib')



def make_prediction(data: dict[str, float]) -> float:
    X = np.array([[
        data['longitude'],
        data['latitude'],
        data['housing_median_age'],
        data['total_rooms'],
        data['total_bedrooms'],
        data['population'],
        data['households'],
        data['median_income']
    ]])
    
    return pridict_model.predict(X)[0]

def make_batch_predictions(data: List[dict]) -> np.ndarray:
    X = np.array([
        [
            x['longitude'],
            x['latitude'],
            x['housing_median_age'],
            x['total_rooms'],
            x['total_bedrooms'],
            x['population'],
            x['households'],
            x['median_income']
        ]
        for x in data
    ])
    
    return pridict_model.predict(X)
    
    
