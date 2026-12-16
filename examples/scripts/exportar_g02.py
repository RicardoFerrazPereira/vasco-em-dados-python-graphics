
from pathlib import Path

import matplotlib.pyplot as plt

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g02_matches
from vedviz.metrics.coaches import prepare_coach_goal_performance

from vedviz.charts.comparisons.g02_coach_goals import (
    plot_g02_coach_goals,
)


# ============================================================
# 1. CARREGAR OS DADOS
# ============================================================

data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)


# ============================================================
# 2. VALIDAR OS DADOS
# ============================================================

df = validate_g02_matches(df)


# ============================================================
# 3. CALCULAR OS INDICADORES
# ============================================================

resultado = prepare_coach_goal_performance(df)


# ============================================================
# 4. GERAR O GRÁFICO
# ============================================================

fig, ax = plot_g02_coach_goals(resultado)


# ============================================================
# 5. EXPORTAR PNG E SVG
# ============================================================

output_dir = Path("output/comparacao_treinadores_vasco")

png_dir = output_dir / "png"
svg_dir = output_dir / "svg"

png_dir.mkdir(parents=True, exist_ok=True)
svg_dir.mkdir(parents=True, exist_ok=True)

png_path = png_dir / "G02_gols_marcados_sofridos.png"
svg_path = svg_dir / "G02_gols_marcados_sofridos.svg"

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
# 6. CONFIRMAÇÃO
# ============================================================

print("\n========== EXPORTAÇÃO G02 ==========")
print(f"PNG: {png_path.resolve()}")
print(f"SVG: {svg_path.resolve()}")
print("Exportação concluída.")
print("====================================")
