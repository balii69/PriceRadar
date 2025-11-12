from fastapi import APIRouter, Query
from typing import Optional
from app.schemas.search import SearchResponse
from app.services.mock_search import mock_search

router = APIRouter()

@router.get("", response_model=SearchResponse)
def get_search(q: str = Query(..., min_length=2), goal: str = "cut", near: Optional[str] = None, limit: int = 20):
    resp = mock_search(q, goal)
    # (limit, near – később implementáljuk)
    return SearchResponse(items=resp.items[:limit])
