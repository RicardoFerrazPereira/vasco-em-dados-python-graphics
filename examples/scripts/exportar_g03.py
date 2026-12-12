
import pandas as pd
import matplotlib.pyplot as plt

from vedviz.charts.comparisons.g03_coach_xg import (
    plot_g03_coach_xg,
)
from vedviz.metrics.coaches import prepare_coach_xg_performance
from vedviz.validation.schemas import validate_g03_matches
from vedviz.io.exporters import save_chart


# Carregar a base consolidada
df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

# Validar os dados
df_validado = validate_g03_matches(df)

# Calcular as métricas
resultado = prepare_coach_xg_performance(df_validado)

# Gerar o gráfico
fig, ax = plot_g03_coach_xg(resultado)

# Exportar PNG e SVG
save_chart(
    fig=fig,
    filename="G03_xG_xGA_brasileiro",
    project_name="comparacao_treinadores_vasco",
    formats=["png", "svg"],
    dpi=300,
)

plt.close(fig)

print("G03 exportado com sucesso!")
