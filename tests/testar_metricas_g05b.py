
import pandas as pd

from vedviz.metrics.coaches import (
    prepare_coach_brazilian_league_ppg_evolution,
)


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

resultados = prepare_coach_brazilian_league_ppg_evolution(df)

print("\nMÉTRICAS G05-B")
print("=" * 75)

print(
    resultados[
        [
            "manager",
            "period",
            "games",
            "wins",
            "draws",
            "losses",
            "points",
            "ppg",
            "start_date",
            "end_date",
        ]
    ].to_string(
        index=False,
        formatters={"ppg": "{:.2f}".format},
    )
)

print("\nVALIDAÇÃO DAS QUANTIDADES")
print("=" * 50)

print(resultados.groupby("manager")["games"].sum())

print("\nVALIDAÇÃO DOS PPGs")
print("=" * 50)

for _, row in resultados.iterrows():
    print(
        f"{row['manager']} | {row['period']} | "
        f"{row['ppg']:.2f}"
    )
