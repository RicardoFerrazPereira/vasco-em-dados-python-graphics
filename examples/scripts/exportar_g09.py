
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from vedviz.metrics.reinforcements import (
    prepare_g09_reinforcements_integration,
)

from vedviz.charts.comparisons.g09_reinforcements_integration import (
    create_g09_reinforcements_chart,
)


# ============================================================
# 1. CARREGAMENTO DOS DADOS
# ============================================================

player_statistics = pd.read_csv(
    "data/raw/estatisticas_jogadores_g14.csv"
)

lineups = pd.read_csv(
    "data/raw/lineups_g14.csv"
)


# ============================================================
# 2. PREPARAÇÃO DOS INDICADORES
# ============================================================

data = prepare_g09_reinforcements_integration(
    player_statistics=player_statistics,
    lineups=lineups,
)


# ============================================================
# 3. CRIAÇÃO DO GRÁFICO
# ============================================================

fig = create_g09_reinforcements_chart(data)


# ============================================================
# 4. EXPORTAÇÃO PNG E SVG
# ============================================================

output_dir = Path("output/comparacao_treinadores_vasco")

png_dir = output_dir / "png"
svg_dir = output_dir / "svg"

png_dir.mkdir(parents=True, exist_ok=True)
svg_dir.mkdir(parents=True, exist_ok=True)

png_path = png_dir / "G09_integracao_cinco_reforcos.png"
svg_path = svg_dir / "G09_integracao_cinco_reforcos.svg"

fig.savefig(
    png_path,
    dpi=300,
    bbox_inches=None,
    facecolor=fig.get_facecolor(),
)

fig.savefig(
    svg_path,
    format="svg",
    bbox_inches=None,
    facecolor=fig.get_facecolor(),
)

plt.close(fig)


# ============================================================
# 5. CONFIRMAÇÃO
# ============================================================

print("\n========== EXPORTAÇÃO G09 ==========")
print(f"PNG: {png_path.resolve()}")
print(f"SVG: {svg_path.resolve()}")
print("Exportação concluída.")
print("====================================")
