import pandas as pd

from vedviz.validation.schemas import validate_g04_matches
from vedviz.metrics.coaches import (
    prepare_coach_defensive_consistency,
)


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

df_validado = validate_g04_matches(df)

resultado = prepare_coach_defensive_consistency(df_validado)

print("\nMÉTRICAS G04 — CONSISTÊNCIA DEFENSIVA")
print("-" * 55)

print(
    resultado[
        [
            "vasco_manager",
            "games",
            "clean_sheets",
            "clean_sheet_pct",
            "games_conceding_2plus",
            "conceding_2plus_pct",
        ]
    ].to_string(index=False)
)