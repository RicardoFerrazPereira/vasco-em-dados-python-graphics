import pandas as pd
import numpy as np

df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

df = df[
    (df["status"] == "finished")
    & (df["tournament_name"] == "Campeonato Brasileiro Série A")
].copy()

df["match_date"] = pd.to_datetime(df["match_date"])

ordem = [
    "Fernando Diniz",
    "Renato Gaúcho",
    "Pedro Emanuel",
]

for treinador in ordem:
    jogos = (
        df[df["vasco_manager"] == treinador]
        .sort_values(["match_date", "match_id"])
        .reset_index(drop=True)
    )

    indices = np.array_split(np.arange(len(jogos)), 3)
    blocos = [jogos.iloc[indice] for indice in indices]

    print(f"\n{treinador}")
    print("-" * 50)

    for i, bloco in enumerate(blocos, start=1):
        if bloco.empty:
            print(f"P{i}: Sem partidas")
            continue

        vitorias = (bloco["result_normal_time"] == "WIN").sum()
        empates = (bloco["result_normal_time"] == "DRAW").sum()
        derrotas = (bloco["result_normal_time"] == "LOSS").sum()

        pontos = vitorias * 3 + empates
        ppg = pontos / len(bloco)

        print(
            f"P{i}: {len(bloco)} jogos | "
            f"{vitorias}V {empates}E {derrotas}D | "
            f"{pontos} pontos | PPG: {ppg:.2f}"
        )

        print(
            f"    Período: {bloco['match_date'].min().date()} "
            f"a {bloco['match_date'].max().date()}"
        )