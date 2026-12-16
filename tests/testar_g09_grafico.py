
import pandas as pd
import matplotlib.pyplot as plt

from vedviz.metrics.reinforcements import (
    prepare_g09_reinforcements_integration,
)

from vedviz.charts.comparisons.g09_reinforcements_integration import (
    create_g09_reinforcements_chart,
)

# Carregar os dados
player_statistics = pd.read_csv(
    "data/raw/estatisticas_jogadores_g14.csv"
)

lineups = pd.read_csv(
    "data/raw/lineups_g14.csv"
)

# Preparar os indicadores
data = prepare_g09_reinforcements_integration(
    player_statistics=player_statistics,
    lineups=lineups,
)

# Criar o gráfico
fig = create_g09_reinforcements_chart(data)

# Exibir na tela
plt.show()
