import pandas as pd
import matplotlib.pyplot as plt

from vedviz.validation.schemas import validate_g04_matches
from vedviz.metrics.coaches import (
    prepare_coach_defensive_consistency,
)
from vedviz.charts.comparisons.g04_defensive_consistency import (
    plot_g04_defensive_consistency,
)


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

df_validado = validate_g04_matches(df)

resultado = prepare_coach_defensive_consistency(df_validado)

fig, ax = plot_g04_defensive_consistency(resultado)

plt.show()