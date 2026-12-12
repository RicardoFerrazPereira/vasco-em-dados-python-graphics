
import matplotlib.pyplot as plt
import pandas as pd

from vedviz.charts.comparisons.g03_coach_xg import (
    plot_g03_coach_xg,
)
from vedviz.metrics.coaches import prepare_coach_xg_performance
from vedviz.validation.schemas import validate_g03_matches


# Carregar a base consolidada
df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

# Validar os dados
df_validado = validate_g03_matches(df)

# Preparar as métricas
resultado = prepare_coach_xg_performance(df_validado)

# Gerar o gráfico
fig, ax = plot_g03_coach_xg(resultado)

# Exibir
plt.show()
