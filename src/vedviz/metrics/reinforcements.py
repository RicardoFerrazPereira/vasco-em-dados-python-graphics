
import pandas as pd


PEDRO_MANAGER = "Pedro Emanuel"
VASCO_TEAM_ID = 1974

REINFORCEMENTS = {
    1186068: "Alan Lescano",
    878830: "Bruno Duarte",
    927308: "Facundo Colidio",
    992652: "Gabriel Pereira",
    928237: "Santiago Sosa",
}


def prepare_g09_reinforcements_integration(
    player_statistics: pd.DataFrame,
    lineups: pd.DataFrame,
) -> dict:
    """
    Prepara os indicadores de integração dos cinco reforços
    durante a passagem de Pedro Emanuel.

    A divisão cronológica considera 34 partidas:
    B1 = 8 partidas; B2 = 13 partidas; B3 = 13 partidas.
    """

    stats_required = {
        "match_id",
        "match_date",
        "team_id",
        "player_id",
        "minutes_played",
        "vasco_manager",
    }

    lineups_required = {
        "match_id",
        "team_id",
        "player_id",
        "starter",
    }

    missing_stats = stats_required - set(player_statistics.columns)
    missing_lineups = lineups_required - set(lineups.columns)

    if missing_stats:
        raise ValueError(
            f"Colunas ausentes nas estatísticas: {sorted(missing_stats)}"
        )

    if missing_lineups:
        raise ValueError(
            f"Colunas ausentes nas escalações: {sorted(missing_lineups)}"
        )

    stats = player_statistics.copy()
    lineup_data = lineups.copy()

    # Filtrar a passagem de Pedro e as partidas do Vasco
    stats = stats[
        stats["vasco_manager"].astype(str).str.contains(
            PEDRO_MANAGER, case=False, na=False
        )
        & (stats["team_id"] == VASCO_TEAM_ID)
    ].copy()

    # Converter datas e ordenar cronologicamente
    stats["match_date"] = pd.to_datetime(
        stats["match_date"],
        format="%m-%d-%y",
        errors="raise",
    )

    matches = (
        stats[["match_id", "match_date"]]
        .drop_duplicates()
        .sort_values(["match_date", "match_id"])
        .reset_index(drop=True)
    )

    if len(matches) != 34:
        raise ValueError(
            f"Esperadas 34 partidas de Pedro; encontradas {len(matches)}."
        )

    # Definir os três blocos cronológicos
    block_definitions = {
        "B1": (0, 8),
        "B2": (8, 21),
        "B3": (21, 34),
    }

    lineup_data = lineup_data[
        (lineup_data["team_id"] == VASCO_TEAM_ID)
        & (lineup_data["match_id"].isin(matches["match_id"]))
    ].copy()

    results = {}

    for block, (start, end) in block_definitions.items():
        block_matches = matches.iloc[start:end]
        match_ids = block_matches["match_id"].tolist()

        block_stats = stats[
            stats["match_id"].isin(match_ids)
        ].copy()

        block_lineups = lineup_data[
            lineup_data["match_id"].isin(match_ids)
        ].copy()

        # Validar escalações titulares
        starters_per_match = (
            block_lineups[block_lineups["starter"] == True]
            .groupby("match_id")["player_id"]
            .nunique()
        )

        if len(starters_per_match) != len(match_ids):
            raise ValueError(
                f"{block}: existem partidas sem escalação titular completa."
            )

        if not (starters_per_match == 11).all():
            raise ValueError(
                f"{block}: uma ou mais partidas não possuem 11 titulares."
            )

        # Minutos dos cinco reforços
        group_stats = block_stats[
            block_stats["player_id"].isin(REINFORCEMENTS)
        ]

        group_minutes = float(
            group_stats["minutes_played"].sum()
        )

        total_minutes = float(
            block_stats["minutes_played"].sum()
        )

        if total_minutes <= 0:
            raise ValueError(
                f"{block}: total de minutos inválido."
            )

        minutes_pct = group_minutes / total_minutes * 100

        # Titularidades dos cinco reforços
        group_starters = block_lineups[
            block_lineups["player_id"].isin(REINFORCEMENTS)
            & (block_lineups["starter"] == True)
        ]

        starter_count = int(
            group_starters[["match_id", "player_id"]]
            .drop_duplicates()
            .shape[0]
        )

        possible_starters = len(match_ids) * 11

        results[block] = {
            "partidas": len(match_ids),
            "minutos_reforcos": group_minutes,
            "minutos_totais": total_minutes,
            "participacao_minutos_pct": minutes_pct,
            "titularidades": starter_count,
            "vagas_titulares": possible_starters,
            "participacao_titularidades_pct": (
                starter_count / possible_starters * 100
            ),
        }

    return {
        "summary": results,
        "player_ids": REINFORCEMENTS,
        "matches": matches,
    }
