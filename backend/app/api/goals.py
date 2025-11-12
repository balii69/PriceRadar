from fastapi import APIRouter
from app.schemas.goals import GoalsRequest, GoalsResponse
from app.services.goals import compute_goals

router = APIRouter()

@router.post("", response_model=GoalsResponse)
def post_goals(payload: GoalsRequest):
    return compute_goals(payload)
