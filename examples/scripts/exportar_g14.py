
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from vedviz.metrics.squad import prepare_g14_squad_continuity
from vedviz.charts.comparisons.g14_squad_continuity import (
    create_g14_squad_continuity_chart,
)

# Carregar os dados
player_statistics = pd.read_csv(
    "data/raw/estatisticas_jogadores_g14.csv"
)

lineups = pd.read_csv(
    "data/raw/lineups_g14.csv"
)

# Preparar os indicadores
data = prepare_g14_squad_continuity(
    player_statistics=player_statistics,
    lineups=lineups,
)

# Criar o gráfico
fig = create_g14_squad_continuity_chart(data)

# Criar diretório de saída, caso não exista
output_dir = Path("outputs/graficos")
output_dir.mkdir(parents=True, exist_ok=True)

# Exportar PNG em 4K
png_path = output_dir / "G14_continuidade_renovacao_elenco.png"

fig.savefig(
    png_path,
    dpi=300,
    facecolor=fig.get_facecolor(),
    format="png",
)

# Exportar SVG vetorial
svg_path = output_dir / "G14_continuidade_renovacao_elenco.svg"

fig.savefig(
    svg_path,
    facecolor=fig.get_facecolor(),
    format="svg",
)

plt.close(fig)

print("G14 exportado com sucesso!")
print(f"PNG: {png_path}")
print(f"SVG: {svg_path}")
