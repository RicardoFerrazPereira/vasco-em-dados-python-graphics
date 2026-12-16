
import pandas as pd

df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

COMPETITION = "Campeonato Brasileiro Série A"

MANAGERS = [
    "Renato Gaúcho",
    "Pedro Emanuel",
]

SHARED_OPPONENTS = [
    "Athletico",
    "Atlético Mineiro",
    "Botafogo",
    "Corinthians",
    "Coritiba",
    "Cruzeiro",
    "Flamengo",
    "Fluminense",
    "Grêmio",
    "Internacional",
    "Palmeiras",
    "Red Bull Bragantino",
    "Remo",
    "São Paulo",
]

matches = df[
    (df["tournament_name"] == COMPETITION)
    & (df["status"] == "finished")
    & (df["vasco_manager"].isin(MANAGERS))
    & (df["opponent_team_name"].isin(SHARED_OPPONENTS))
].copy()

matches["match_date"] = pd.to_datetime(
    matches["match_date"]
)

for manager in MANAGERS:
    manager_matches = matches[
        matches["vasco_manager"] == manager
    ]

    opponents = set(
        manager_matches["opponent_team_name"]
    )

    assert len(manager_matches) == 14, (
        f"{manager}: quantidade incorreta de jogos."
    )

    assert len(opponents) == 14, (
        f"{manager}: adversários repetidos ou ausentes."
    )

    assert opponents == set(SHARED_OPPONENTS), (
        f"{manager}: conjunto de adversários diferente."
    )

    assert manager_matches["match_id"].is_unique, (
        f"{manager}: existem partidas duplicadas."
    )

    print(f"\n{manager}: validação aprovada!")
    print(f"Jogos: {len(manager_matches)}")
    print(f"Adversários: {len(opponents)}")

print("\nG08: VALIDAÇÃO DOS CONFRONTOS CONCLUÍDA!")
