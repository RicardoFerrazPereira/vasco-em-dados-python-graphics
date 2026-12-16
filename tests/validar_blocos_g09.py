
import pandas as pd

stats = pd.read_csv("data/raw/estatisticas_jogadores_g14.csv")
lineups = pd.read_csv("data/raw/lineups_g14.csv")

player_ids = {
    1186068,  # Alan Lescano
    878830,   # Bruno Duarte
    927308,   # Facundo Colidio
    992652,   # Gabriel Pereira
    928237,   # Santiago Sosa
}

pedro = stats[
    stats["vasco_manager"].astype(str).str.contains(
        "Pedro Emanuel", case=False, na=False
    )
].copy()

matches = (
    pedro[["match_id", "match_date"]]
    .drop_duplicates()
    .sort_values("match_date")
    .reset_index(drop=True)
)

blocks = {
    "B1": matches.iloc[:8]["match_id"].tolist(),
    "B2": matches.iloc[8:21]["match_id"].tolist(),
    "B3": matches.iloc[21:34]["match_id"].tolist(),
}

vasco_id = 1974

for block, match_ids in blocks.items():
    block_stats = pedro[pedro["match_id"].isin(match_ids)]

    group_minutes = block_stats[
        block_stats["player_id"].isin(player_ids)
    ]["minutes_played"].sum()

    total_minutes = block_stats["minutes_played"].sum()

    block_lineups = lineups[
        (lineups["match_id"].isin(match_ids))
        & (lineups["team_id"] == vasco_id)
    ]

    group_starters = block_lineups[
        (block_lineups["player_id"].isin(player_ids))
        & (block_lineups["starter"] == True)
    ].shape[0]

    possible_starters = len(match_ids) * 11
    percentage = (
        group_minutes / total_minutes * 100
        if total_minutes else 0
    )

    print(f"\n{block} — {len(match_ids)} partidas")
    print(f"Minutos dos cinco reforços: {group_minutes}")
    print(f"Minutos totais: {total_minutes}")
    print(f"Participação: {percentage:.1f}%")
    print(
        f"Titularidades: {group_starters}/{possible_starters}"
    )
