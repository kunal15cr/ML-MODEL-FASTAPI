from pydantic import BaseModel, Field, StrictInt


class InputSchema(BaseModel):
    longitude : float
    latitude : float
    housing_median_age : StrictInt = Field(..., ge=0)
    total_rooms : StrictInt = Field(..., ge=0)
    total_bedrooms : StrictInt = Field(...,ge=0)
    population : int = Field(..., ge=0)
    households : float = Field(..., ge=0)
    median_income : float = Field(..., ge=0)
    

class OutputSchema(BaseModel):
    prediction : float