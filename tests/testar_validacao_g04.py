import pandas as pd

from vedviz.validation.schemas import validate_g04_matches


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

df_validado = validate_g04_matches(df)

print("\nVALIDAÇÃO G04")
print("-" * 40)

print(f"Total de partidas: {len(df_validado)}")

print("\nPartidas por treinador:")
print(df_validado["vasco_manager"].value_counts())

print("\nJogos sem sofrer gols:")
print(
    df_validado[df_validado["opponent_score"] == 0]
    .groupby("vasco_manager")
    .size()
)

print("\nJogos sofrendo 2 ou mais gols:")
print(
    df_validado[df_validado["opponent_score"] >= 2]
    .groupby("vasco_manager")
    .size()
)

print("\nValores ausentes em gols sofridos:")
print(df_validado["opponent_score"].isna().sum())