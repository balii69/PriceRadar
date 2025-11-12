from app.schemas.goals import GoalsRequest, GoalsResponse
from math import ceil

ACTIVITY_MAP = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9
}

def mifflin_st_jeor(sex: str, age: int, height_cm: int, weight_kg: float) -> float:
    # BMR
    if sex.lower() == "male":
        return 10*weight_kg + 6.25*height_cm - 5*age + 5
    return 10*weight_kg + 6.25*height_cm - 5*age - 161

def compute_goals(req: GoalsRequest) -> GoalsResponse:
    bmr = mifflin_st_jeor(req.sex, req.age, req.height_cm, req.weight_kg)
    mult = ACTIVITY_MAP.get(req.activity, 1.375)
    tdee = bmr * mult

    if req.goal == "cut":
        kcal = int(tdee * 0.85)  # ~15% deficit
        p_low = 1.8
        p_high = 2.2
    elif req.goal == "bulk":
        kcal = int(tdee * 1.10)  # ~10% surplus
        p_low = 1.6
        p_high = 2.0
    else:
        kcal = int(tdee)
        p_low = 1.6
        p_high = 2.0

    protein_range = (ceil(req.weight_kg * p_low), ceil(req.weight_kg * p_high))
    # középre célozzunk
    protein_target = ceil((protein_range[0] + protein_range[1]) / 2)
    return GoalsResponse(kcal=kcal, protein_g=protein_target, protein_range_g=protein_range)
