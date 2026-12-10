
from pathlib import Path

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g02_matches
from vedviz.metrics.coaches import prepare_coach_goal_performance


# 1. Carregar os dados
data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)

# 2. Validar os registros
df = validate_g02_matches(df)

# 3. Preparar os indicadores
resultado = prepare_coach_goal_performance(df)

# 4. Ordenar pelo número de gols marcados por jogo
resultado = resultado.sort_values(
    "gols_marcados_por_jogo",
    ascending=False,
)

# 5. Exibir os resultados
print("\nINDICADORES DO G02")
print("=" * 100)

print(
    resultado.to_string(
        index=False,
        formatters={
            "gols_marcados_por_jogo": "{:.2f}".format,
            "gols_sofridos_por_jogo": "{:.2f}".format,
        },
    )
)

print("\nTeste concluído!")
