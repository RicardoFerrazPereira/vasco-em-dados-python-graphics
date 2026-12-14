
import pandas as pd
import matplotlib.pyplot as plt

from vedviz.metrics.coaches import (
    prepare_coach_brazilian_league_ppg_evolution,
)

from vedviz.charts.comparisons.g05b_coach_brazilian_ppg import (
    plot_g05b_coach_brazilian_ppg,
)

from vedviz.style.theme import apply_theme
from vedviz.style.fonts import configure_fonts


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

configure_fonts()
apply_theme("dark")

metricas = prepare_coach_brazilian_league_ppg_evolution(df)

fig, ax = plot_g05b_coach_brazilian_ppg(metricas)

plt.show()
