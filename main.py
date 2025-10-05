from fastapi import FastAPI
from schemas import InputSchema, OutputSchema
from pridict import make_pridiction


app = FastAPI()

@app.get("/")
def index():
    return {"message": "Welcome to the Prediction API"}


@app.post("/pridict", response_model=OutputSchema)
def pridict(data: InputSchema):
    prediction = make_pridiction(data.model_dump())
    return {"prediction": round(prediction,2)}

