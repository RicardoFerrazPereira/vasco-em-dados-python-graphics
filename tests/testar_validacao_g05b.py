
import pandas as pd

from vedviz.validation.schemas import validate_g05b_matches


df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

jogos = validate_g05b_matches(df)

print("\nVALIDAÇÃO G05-B CONCLUÍDA")
print("=" * 50)

print(f"Total de partidas: {len(jogos)}")

print("\nPartidas por treinador:")
print(
    jogos.groupby("vasco_manager")
    .size()
)

print("\nPeríodo da base:")
print(f"Início: {jogos['match_date'].min().date()}")
print(f"Fim: {jogos['match_date'].max().date()}")

print("\nCompetições:")
print(jogos["tournament_name"].value_counts())

print("\nResultados:")
print(jogos["result_normal_time"].value_counts())
