from app.schemas.search import SearchResponse, SearchItem
from app.services.scoring import cut_score, bulk_score

SAMPLE = [
    SearchItem(
        product_id=123, name="Csirkemell filé 1kg", store="Lidl",
        price_huf=1599, unit_price_huf_per_100g=160.0,
        kcal_100=110, protein_100=23, fiber_100=0, sugar_100=0,
        ft_per_10g_protein=70.0, ft_per_100kcal=145.0,
        protein_per_100kcal=20.9, labels=["🔥 NAGYON JÓ DEAL"]
    ),
    SearchItem(
        product_id=456, name="Natúr tonhal konzerv 160g", store="Penny",
        price_huf=499, unit_price_huf_per_100g=312.0,
        kcal_100=116, protein_100=24, fiber_100=0, sugar_100=0,
        ft_per_10g_protein=130.0, ft_per_100kcal=430.0,
        protein_per_100kcal=20.7, labels=["AKCIÓ"]
    )
]

def mock_search(q: str, goal: str = "cut") -> SearchResponse:
    items = [s for s in SAMPLE if q.lower() in s.name.lower()]
    # rendezzünk pontszám szerint
    def to_dict(it: SearchItem):  # egyszerű átkonvertálás a score-hoz
        return {
            "protein_per_100kcal": it.protein_per_100kcal,
            "fiber_100": it.fiber_100,
            "ft_per_10g_protein": it.ft_per_10g_protein,
            "ft_per_100kcal": it.ft_per_100kcal,
            "sugar_100": it.sugar_100
        }
    if goal == "cut":
        items.sort(key=lambda it: cut_score(to_dict(it)), reverse=True)
    else:
        items.sort(key=lambda it: bulk_score(to_dict(it)), reverse=True)
    return SearchResponse(items=items)
