def cut_score(item: dict) -> float:
    # item: dict-szerű, kulcsok: protein_per_100kcal, fiber_100, ft_per_10g_protein, sugar_100
    protein_density = item.get("protein_per_100kcal", 0)
    fiber = item.get("fiber_100", 0)
    protein_per_huf = 1.0 / max(item.get("ft_per_10g_protein", 1e9), 1)  # minél olcsóbb fehérje, annál jobb
    sugar = item.get("sugar_100", 0)
    return 0.5*protein_density + 0.2*(fiber/5.0) + 0.2*protein_per_huf - 0.1*(sugar/10.0)

def bulk_score(item: dict) -> float:
    kcal_per_huf = 1.0 / max(item.get("ft_per_100kcal", 1e9), 1)
    protein_per_huf = 1.0 / max(item.get("ft_per_10g_protein", 1e9), 1)
    practicality = 1.0  # később: tartósság/főzési idő
    return 0.5*kcal_per_huf + 0.3*protein_per_huf + 0.2*practicality
