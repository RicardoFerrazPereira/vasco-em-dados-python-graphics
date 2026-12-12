
import pandas as pd

from vedviz.metrics.coaches import prepare_coach_xg_performance
from vedviz.validation.schemas import validate_g03_matches


# Carregar a base consolidada
df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

# Validar os dados
df_validado = validate_g03_matches(df)

# Calcular as métricas
resultado = prepare_coach_xg_performance(df_validado)

# Organizar a apresentação
resultado = resultado.sort_values(
    "treinador"
)

# Exibir resultados
print("\nMÉTRICAS G03 — xG E xGA")
print("=" * 75)

colunas = [
    "treinador",
    "jogos",
    "xg_total",
    "xga_total",
    "xg_por_jogo",
    "xga_por_jogo",
    "diferenca_esperada",
]

print(
    resultado[colunas].to_string(
        index=False,
        formatters={
            "xg_total": "{:.2f}".format,
            "xga_total": "{:.2f}".format,
            "xg_por_jogo": "{:.2f}".format,
            "xga_por_jogo": "{:.2f}".format,
            "diferenca_esperada": "{:+.2f}".format,
        },
    )
)

print("\nTeste das métricas concluído!")
