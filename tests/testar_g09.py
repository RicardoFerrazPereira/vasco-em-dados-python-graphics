
import pandas as pd

from vedviz.metrics.reinforcements import (
    prepare_g09_reinforcements_integration,
)

# Carregar os dados
player_statistics = pd.read_csv(
    "data/raw/estatisticas_jogadores_g14.csv"
)

lineups = pd.read_csv(
    "data/raw/lineups_g14.csv"
)

# Executar a preparação das métricas
data = prepare_g09_reinforcements_integration(
    player_statistics=player_statistics,
    lineups=lineups,
)

# Exibir os resultados
print("\n========== G09 — INTEGRAÇÃO DOS REFORÇOS ==========\n")

for block, indicators in data["summary"].items():
    print(f"{block} — {indicators['partidas']} partidas")
    print(
        f"Minutos dos reforços: "
        f"{indicators['minutos_reforcos']:.0f}"
    )
    print(
        f"Minutos totais: "
        f"{indicators['minutos_totais']:.0f}"
    )
    print(
        f"Participação nos minutos: "
        f"{indicators['participacao_minutos_pct']:.1f}%"
    )
    print(
        f"Titularidades: "
        f"{indicators['titularidades']}/"
        f"{indicators['vagas_titulares']}"
    )
    print(
        f"Participação nas titularidades: "
        f"{indicators['participacao_titularidades_pct']:.1f}%"
    )
    print()

print("Jogadores considerados:")
for player_id, player_name in data["player_ids"].items():
    print(f"{player_name}: {player_id}")

print("====================================================")
