from pathlib import Path

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g02_matches
from vedviz.metrics.coaches import prepare_coach_goal_performance
from vedviz.charts.comparisons.g02_coach_goals import (
    plot_g02_coach_goals,
)


# 1. Carregar os dados
data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)

# 2. Validar os dados
df = validate_g02_matches(df)

# 3. Calcular os indicadores
resultado = prepare_coach_goal_performance(df)

# 4. Gerar o gráfico
fig, ax = plot_g02_coach_goals(resultado)

# 5. Exibir o gráfico
import matplotlib.pyplot as plt

plt.show()