
from pathlib import Path

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g02_matches


# Carrega os dados
data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)

# Executa a validação
df_validado = validate_g02_matches(df)

print("\nVALIDAÇÃO DO G02 CONCLUÍDA!")
print("-" * 40)

print(f"Partidas validadas: {len(df_validado)}")

print("\nGols marcados pelo Vasco:")
print(df_validado["vasco_score"].sum())

print("\nGols sofridos pelo Vasco:")
print(df_validado["opponent_score"].sum())

print("\nTreinadores encontrados:")

for treinador in sorted(df_validado["vasco_manager"].unique()):
    total = (
        df_validado["vasco_manager"] == treinador
    ).sum()

    print(f"{treinador}: {total} partidas")

print("\nTodos os testes passaram!")
