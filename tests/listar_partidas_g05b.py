import pandas as pd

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

    print(f"\n{'=' * 70}")
    print(f"{treinador} — {len(jogos)} partidas")
    print("=" * 70)

    for i, jogo in jogos.iterrows():
        print(
            f"{i + 1:02d} | "
            f"{jogo['match_date'].date()} | "
            f"{jogo['result_normal_time']} | "
            f"{jogo['vasco_score']} x {jogo['opponent_score']} | "
            f"{jogo['opponent_team_name']}"
        )