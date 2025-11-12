from pydantic import BaseModel
from typing import List, Optional

class SearchItem(BaseModel):
    product_id: int
    name: str
    store: str
    price_huf: int
    unit_price_huf_per_100g: float
    kcal_100: float
    protein_100: float
    fiber_100: float
    sugar_100: float
    ft_per_10g_protein: float
    ft_per_100kcal: float
    protein_per_100kcal: float
    labels: list[str] = []
    distance_km: Optional[float] = None

class SearchResponse(BaseModel):
    items: List[SearchItem]
