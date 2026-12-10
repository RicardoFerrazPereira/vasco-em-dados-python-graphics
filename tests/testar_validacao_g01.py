
from pathlib import Path

from vedviz.io.loaders import load_csv
from vedviz.validation.schemas import validate_g01_matches


# Caminho do arquivo
DATA_PATH = Path("data/raw/comparacoes_tecnicos_vasco.csv")


# Carrega os dados
df = load_csv(DATA_PATH)


# Executa a validação
df_validado = validate_g01_matches(df)


# Exibe o resultado
print("\nVALIDAÇÃO DO G01 CONCLUÍDA!")
print("-" * 40)

print(f"Partidas validadas: {len(df_validado)}")
print(f"Colunas disponíveis: {len(df_validado.columns)}")

print("\nTreinadores encontrados:")

for treinador in sorted(df_validado["vasco_manager"].unique()):
    total = (df_validado["vasco_manager"] == treinador).sum()
    print(f"{treinador}: {total} partidas")

print("\nResultados encontrados:")
print(df_validado["result_normal_time"].value_counts())

print("\nTodos os testes passaram!")
