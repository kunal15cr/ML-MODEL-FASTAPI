from fastapi import FastAPI
from schemas import InputSchema, OutputSchema
from pridict import make_prediction, make_batch_predictions
from typing import List

app = FastAPI()

@app.get("/")
def index():
    return {"message": "Welcome to the Prediction API"}


@app.post("/pridict", response_model=OutputSchema)
def pridict(data: InputSchema):
    prediction = make_prediction(data.model_dump())
    return OutputSchema(prediction=round(prediction,2))


@app.post("/batch_pridict", response_model=List[OutputSchema])
def batch_pridict(data: List[InputSchema]):
    predictions = make_batch_predictions([item.model_dump() for item in data])
    return [OutputSchema(prediction=round(pred,2)) for pred in predictions]
