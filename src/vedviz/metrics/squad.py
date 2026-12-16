
"""
Métricas de continuidade e renovação do elenco.

Analisa a interseção de jogadores utilizados por treinadores
e verifica a continuidade da escalação titular na transição.
"""

import pandas as pd


def prepare_g14_squad_continuity(
    player_statistics: pd.DataFrame,
    lineups: pd.DataFrame,
) -> dict:
    """
    Prepara os dados do G14 — Continuidade e renovação do elenco.

    Considera jogadores com did_play = True e identifica
    os jogadores pelos respectivos player_id.

    Retorna:
    - totais de jogadores por treinador;
    - jogadores exclusivos e compartilhados;
    - percentual de continuidade;
    - comparação dos titulares da última partida de Renato
      com os titulares da primeira partida de Pedro.
    """

    required_stats = [
        "match_id",
        "match_date",
        "player_id",
        "player_name",
        "did_play",
        "vasco_manager",
    ]

    required_lineups = [
        "match_id",
        "team_id",
        "player_id",
        "player_name",
        "starter",
    ]

    missing_stats = [
        column for column in required_stats
        if column not in player_statistics.columns
    ]

    missing_lineups = [
        column for column in required_lineups
        if column not in lineups.columns
    ]

    if missing_stats:
        raise ValueError(
            f"Colunas ausentes nas estatísticas: {missing_stats}"
        )

    if missing_lineups:
        raise ValueError(
            f"Colunas ausentes em lineups: {missing_lineups}"
        )

    managers = ["Renato Gaúcho", "Pedro Emanuel"]

    stats = player_statistics[
        player_statistics["vasco_manager"].isin(managers)
    ].copy()

    stats = stats[
        (stats["did_play"] == True)
        & stats["player_id"].notna()
    ].copy()

    if stats.empty:
        raise ValueError(
            "Não existem participações válidas para os treinadores."
        )

    # Conjuntos de jogadores por treinador

    renato_players = set(
        stats.loc[
            stats["vasco_manager"] == "Renato Gaúcho",
            "player_id",
        ].astype(int)
    )

    pedro_players = set(
        stats.loc[
            stats["vasco_manager"] == "Pedro Emanuel",
            "player_id",
        ].astype(int)
    )

    if not renato_players or not pedro_players:
        raise ValueError(
            "Não foi possível identificar jogadores dos dois períodos."
        )

    shared_players = renato_players & pedro_players
    renato_only = renato_players - pedro_players
    pedro_only = pedro_players - renato_players

    continuity_pct = (
        len(shared_players) / len(pedro_players) * 100
    )

    # Identificação da última partida de Renato
    # e da primeira partida de Pedro

    matches = (
        stats[
            ["match_id", "match_date", "vasco_manager"]
        ]
        .drop_duplicates()
        .copy()
    )

    matches["match_date"] = pd.to_datetime(
        matches["match_date"],
        format="%m-%d-%y",
        errors="coerce",
    )

    if matches["match_date"].isna().any():
        raise ValueError(
            "Existem datas inválidas ou em formato inesperado."
        )

    renato_last = (
        matches[matches["vasco_manager"] == "Renato Gaúcho"]
        .sort_values(["match_date", "match_id"])
        .iloc[-1]
    )

    pedro_first = (
        matches[matches["vasco_manager"] == "Pedro Emanuel"]
        .sort_values(["match_date", "match_id"])
        .iloc[0]
    )

    # Escalações titulares do Vasco

    vasco_lineups = lineups[
        (lineups["team_id"] == 1974)
        & (lineups["starter"] == True)
    ].copy()

    renato_xi = vasco_lineups[
        vasco_lineups["match_id"] == renato_last["match_id"]
    ]

    pedro_xi = vasco_lineups[
        vasco_lineups["match_id"] == pedro_first["match_id"]
    ]

    if len(renato_xi) != 11 or len(pedro_xi) != 11:
        raise ValueError(
            "Não foi possível validar as duas escalações com 11 titulares."
        )

    renato_xi_ids = set(renato_xi["player_id"].astype(int))
    pedro_xi_ids = set(pedro_xi["player_id"].astype(int))

    same_starting_xi = renato_xi_ids == pedro_xi_ids

    # Resumo dos indicadores

    summary = {
        "jogadores_renato": len(renato_players),
        "jogadores_pedro": len(pedro_players),
        "jogadores_comuns": len(shared_players),
        "exclusivos_renato": len(renato_only),
        "exclusivos_pedro": len(pedro_only),
        "continuidade_pct": continuity_pct,
        "ultima_partida_renato": int(renato_last["match_id"]),
        "primeira_partida_pedro": int(pedro_first["match_id"]),
        "titulares_renato": len(renato_xi_ids),
        "titulares_pedro": len(pedro_xi_ids),
        "titulares_em_comum": len(
            renato_xi_ids & pedro_xi_ids
        ),
        "mesma_escalacao": same_starting_xi,
    }

    return {
        "summary": summary,
        "renato_only": renato_only,
        "shared_players": shared_players,
        "pedro_only": pedro_only,
        "starting_xi": (
            renato_xi[
                ["player_id", "player_name"]
            ]
            .sort_values("player_name")
            .reset_index(drop=True)
        ),
    }
