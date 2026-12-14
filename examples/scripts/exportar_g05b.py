
import pandas as pd
import matplotlib.pyplot as plt

from vedviz.validation.schemas import validate_g05b_matches
from vedviz.metrics.coaches import (
    prepare_coach_brazilian_league_ppg_evolution,
)
from vedviz.charts.comparisons.g05b_coach_brazilian_ppg import (
    plot_g05b_coach_brazilian_ppg,
)
from vedviz.io.exporters import save_chart


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

df_validado = validate_g05b_matches(df)

resultado = prepare_coach_brazilian_league_ppg_evolution(
    df_validado
)

fig, ax = plot_g05b_coach_brazilian_ppg(resultado)

save_chart(
    fig=fig,
    filename="G05B_evolucao_ppg_brasileiro",
    project_name="comparacao_treinadores_vasco",
    formats=["png", "svg"],
    dpi=300,
)

plt.close(fig)

print("G05-B exportado com sucesso!")
