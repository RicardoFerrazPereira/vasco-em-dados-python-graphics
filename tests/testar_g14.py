
import pandas as pd

from vedviz.metrics.squad import prepare_g14_squad_continuity


# LEITURA DOS ARQUIVOS

player_statistics = pd.read_csv(
    "data/raw/estatisticas_jogadores_g14.csv"
)

lineups = pd.read_csv(
    "data/raw/lineups_g14.csv"
)


# PREPARAÇÃO DOS DADOS

result = prepare_g14_squad_continuity(
    player_statistics=player_statistics,
    lineups=lineups,
)


# RESULTADO DA VALIDAÇÃO

print("\n========== G14 — CONTINUIDADE DO ELENCO ==========\n")

for indicator, value in result["summary"].items():
    print(f"{indicator}: {value}")


print("\n========== ESCALAÇÃO TITULAR REPETIDA ==========\n")

print(
    result["starting_xi"].to_string(index=False)
)

print("\n=================================================\n")
