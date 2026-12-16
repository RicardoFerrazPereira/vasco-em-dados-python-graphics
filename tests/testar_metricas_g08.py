
import pandas as pd

from vedviz.metrics.coaches import (
    prepare_g08_same_opponents_comparison,
)


df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

result = prepare_g08_same_opponents_comparison(df)

print("\nCOMPARAÇÃO G08 — RENATO X PEDRO")
print("=" * 65)

print(
    result.to_string(
        index=False,
        formatters={
            "pontos_por_jogo": "{:.2f}".format,
        },
    )
)

print("\nVALIDAÇÃO DOS RESULTADOS ESPERADOS")
print("=" * 65)

expected = {
    "Renato Gaúcho": {
        "jogos": 14,
        "vitorias": 5,
        "empates": 4,
        "derrotas": 5,
        "pontos": 19,
        "gols_marcados": 19,
        "gols_sofridos": 23,
        "saldo_gols": -4,
        "jogos_casa": 8,
        "jogos_fora": 6,
    },
    "Pedro Emanuel": {
        "jogos": 14,
        "vitorias": 8,
        "empates": 1,
        "derrotas": 5,
        "pontos": 25,
        "gols_marcados": 24,
        "gols_sofridos": 18,
        "saldo_gols": 6,
        "jogos_casa": 6,
        "jogos_fora": 8,
    },
}

for manager, indicators in expected.items():
    row = result[
        result["treinador"] == manager
    ].iloc[0]

    for column, expected_value in indicators.items():
        actual_value = row[column]

        assert actual_value == expected_value, (
            f"{manager}: {column} esperado "
            f"{expected_value}, encontrado {actual_value}."
        )

    print(f"{manager}: indicadores aprovados!")

assert abs(
    result.loc[
        result["treinador"] == "Renato Gaúcho",
        "pontos_por_jogo",
    ].iloc[0] - 1.36
) < 0.01

assert abs(
    result.loc[
        result["treinador"] == "Pedro Emanuel",
        "pontos_por_jogo",
    ].iloc[0] - 1.79
) < 0.01

print("\nG08: TODAS AS MÉTRICAS FORAM VALIDADAS!")
