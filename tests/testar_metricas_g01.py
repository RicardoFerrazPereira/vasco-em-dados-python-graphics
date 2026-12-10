
from pathlib import Path

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g01_matches
from vedviz.metrics.coaches import prepare_coach_performance


# Carrega a base de partidas
data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)

# Valida os registros
df = validate_g01_matches(df)

# Prepara os indicadores do G01
resultado = prepare_coach_performance(df)

# Ordena pelo aproveitamento em pontos por jogo
resultado = resultado.sort_values(
    "pontos_por_jogo",
    ascending=False,
)

# Exibe a tabela
print("\nINDICADORES DO G01")
print("=" * 75)

print(
    resultado.to_string(
        index=False,
        formatters={
            "pontos_por_jogo": "{:.2f}".format,
            "aproveitamento": "{:.1f}%".format,
        },
    )
)

print("\nTeste concluído!")
