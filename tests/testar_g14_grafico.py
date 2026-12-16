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

# Exibir na tela
plt.show()