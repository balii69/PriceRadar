from pydantic import BaseModel, Field, PositiveInt

class GoalsRequest(BaseModel):
    sex: str = Field(..., description="male|female")
    age: PositiveInt
    height_cm: PositiveInt
    weight_kg: float
    activity: str = Field(..., description="sedentary|light|moderate|active|very_active")
    goal: str = Field(..., description="cut|bulk|maintain")

class GoalsResponse(BaseModel):
    kcal: int
    protein_g: int
    protein_range_g: tuple[int, int]
