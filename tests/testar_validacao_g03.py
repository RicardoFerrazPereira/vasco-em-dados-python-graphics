
import pandas as pd

from vedviz.validation.schemas import validate_g03_matches


# Carregar a base consolidada
df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

# Executar a validação do G03
df_validado = validate_g03_matches(df)

# Exibir resultados
print("\nVALIDAÇÃO G03 — xG E xGA")
print("=" * 45)

print(f"Partidas válidas: {len(df_validado)}")

print("\nPartidas por treinador:")

contagem = (
    df_validado.groupby("vasco_manager")
    .size()
    .sort_values(ascending=False)
)

print(contagem)

print("\nConferência dos indicadores:")

print(
    df_validado[
        [
            "vasco_manager",
            "vasco_expected_goals",
            "opponent_expected_goals",
        ]
    ].isna().sum()
)

print("\nValidação concluída com sucesso!")
