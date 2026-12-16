import pandas as pd

from vedviz.metrics.coaches import prepare_g08_same_opponents_comparison
from vedviz.charts.comparisons.g08_same_opponents import (
    create_g08_same_opponents_chart,
)

# Carregar os dados
df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

# Preparar as métricas
comparison = prepare_g08_same_opponents_comparison(df)

# Gerar o gráfico
fig = create_g08_same_opponents_chart(comparison)

# Salvar uma prévia para conferência
fig.savefig(
    "G08_teste_visual.png",
    dpi=150,
    bbox_inches="tight",
    facecolor=fig.get_facecolor(),
)

print("Prévia do G08 gerada com sucesso: G08_teste_visual.png")