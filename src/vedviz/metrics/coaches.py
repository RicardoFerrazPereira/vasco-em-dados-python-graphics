
"""
Métricas de desempenho de treinadores.

Prepara indicadores de desempenho a partir
dos registros individuais de partidas.
"""

import pandas as pd


def prepare_coach_performance(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula os indicadores de desempenho por treinador.

    Utiliza exclusivamente partidas finalizadas
    e o resultado do tempo normal.
    """

    required_columns = [
        "vasco_manager",
        "status",
        "result_normal_time",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    finished_matches = dataframe[
        dataframe["status"] == "finished"
    ].copy()

    if finished_matches.empty:
        raise ValueError(
            "Não existem partidas finalizadas para análise."
        )

    grouped = finished_matches.groupby("vasco_manager")

    summary = grouped["result_normal_time"].agg(
        jogos="count",
        vitorias=lambda values: (values == "WIN").sum(),
        empates=lambda values: (values == "DRAW").sum(),
        derrotas=lambda values: (values == "LOSS").sum(),
    ).reset_index()

    summary = summary.rename(
        columns={"vasco_manager": "treinador"}
    )

    summary["pontos"] = (
        summary["vitorias"] * 3
        + summary["empates"]
    )

    summary["pontos_por_jogo"] = (
        summary["pontos"] / summary["jogos"]
    )

    summary["aproveitamento"] = (
        summary["pontos"]
        / (summary["jogos"] * 3)
        * 100
    )

    return summary


def prepare_coach_goal_performance(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Calcula indicadores ofensivos e defensivos por treinador.

    Indicadores:
    - Jogos;
    - Gols marcados;
    - Gols sofridos;
    - Gols marcados por jogo;
    - Gols sofridos por jogo;
    - Saldo de gols.
    """

    required_columns = [
        "vasco_manager",
        "status",
        "vasco_score",
        "opponent_score",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    finished_matches = dataframe[
        dataframe["status"] == "finished"
    ].copy()

    if finished_matches.empty:
        raise ValueError(
            "Não existem partidas finalizadas para análise."
        )

    grouped = finished_matches.groupby("vasco_manager")

    summary = grouped.agg(
        jogos=("vasco_score", "count"),
        gols_marcados=("vasco_score", "sum"),
        gols_sofridos=("opponent_score", "sum"),
    ).reset_index()

    summary = summary.rename(
        columns={"vasco_manager": "treinador"}
    )

    summary["gols_marcados_por_jogo"] = (
        summary["gols_marcados"] / summary["jogos"]
    )

    summary["gols_sofridos_por_jogo"] = (
        summary["gols_sofridos"] / summary["jogos"]
    )

    summary["saldo_gols"] = (
        summary["gols_marcados"]
        - summary["gols_sofridos"]
    )

    return summary


def prepare_coach_xg_performance(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula o desempenho de xG e xGA por treinador.

    Considera exclusivamente partidas finalizadas do
    Campeonato Brasileiro Série A.

    Indicadores:
    - Jogos com dados válidos;
    - xG médio por jogo;
    - xGA médio por jogo;
    - Diferença esperada (xG - xGA).
    """

    required_columns = [
        "vasco_manager",
        "tournament_name",
        "status",
        "vasco_expected_goals",
        "opponent_expected_goals",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    brazilian_matches = dataframe[
        (dataframe["tournament_name"] == "Campeonato Brasileiro Série A")
        & (dataframe["status"] == "finished")
    ].copy()

    if brazilian_matches.empty:
        raise ValueError(
            "Não existem partidas finalizadas do Brasileirão."
        )

    if brazilian_matches[
        ["vasco_expected_goals", "opponent_expected_goals"]
    ].isna().any().any():
        raise ValueError(
            "Existem valores ausentes de xG ou xGA."
        )

    summary = (
        brazilian_matches
        .groupby("vasco_manager")
        .agg(
            jogos=("vasco_expected_goals", "count"),
            xg_total=("vasco_expected_goals", "sum"),
            xga_total=("opponent_expected_goals", "sum"),
            xg_por_jogo=("vasco_expected_goals", "mean"),
            xga_por_jogo=("opponent_expected_goals", "mean"),
        )
        .reset_index()
    )

    summary = summary.rename(
        columns={"vasco_manager": "treinador"}
    )

    summary["diferenca_esperada"] = (
        summary["xg_por_jogo"] - summary["xga_por_jogo"]
    )

    return summary


def prepare_coach_defensive_consistency(dataframe):
    required_columns = [
        "vasco_manager",
        "opponent_score",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    if dataframe[required_columns].isna().any().any():
        raise ValueError(
            "Existem valores ausentes nas colunas necessárias."
        )

    if (dataframe["opponent_score"] < 0).any():
        raise ValueError("Gols sofridos não podem ser negativos.")

    resultado = (
        dataframe
        .groupby("vasco_manager")
        .agg(
            games=("opponent_score", "size"),
            clean_sheets=(
                "opponent_score",
                lambda valores: (valores == 0).sum(),
            ),
            games_conceding_2plus=(
                "opponent_score",
                lambda valores: (valores >= 2).sum(),
            ),
        )
        .reset_index()
    )

    resultado["clean_sheet_pct"] = (
        resultado["clean_sheets"]
        / resultado["games"]
        * 100
    )

    resultado["conceding_2plus_pct"] = (
        resultado["games_conceding_2plus"]
        / resultado["games"]
        * 100
    )

    return resultado


def prepare_coach_brazilian_league_ppg_evolution(dataframe):
    import pandas as pd

    from vedviz.validation.schemas import (
        G05B_MANAGERS,
        validate_g05b_matches,
    )

    period_distribution = {
        "Fernando Diniz": [11, 16, 6],
        "Renato Gaúcho": [7, 3, 4],
        "Pedro Emanuel": [5, 7, 8],
    }

    matches = validate_g05b_matches(dataframe)

    results = []

    for manager in G05B_MANAGERS:
        manager_matches = (
            matches[matches["vasco_manager"] == manager]
            .sort_values(["match_date", "match_id"])
            .reset_index(drop=True)
        )

        expected_games = sum(period_distribution[manager])

        if len(manager_matches) != expected_games:
            raise ValueError(
                f"{manager}: esperado {expected_games} jogos, "
                f"mas foram encontrados {len(manager_matches)}."
            )

        start_index = 0

        for period_number, games_count in enumerate(
            period_distribution[manager],
            start=1,
        ):
            period_matches = manager_matches.iloc[
                start_index:start_index + games_count
            ].copy()

            start_index += games_count

            wins = (
                period_matches["result_normal_time"] == "WIN"
            ).sum()

            draws = (
                period_matches["result_normal_time"] == "DRAW"
            ).sum()

            losses = (
                period_matches["result_normal_time"] == "LOSS"
            ).sum()

            points = (wins * 3) + draws
            ppg = points / games_count

            results.append(
                {
                    "manager": manager,
                    "period": f"P{period_number}",
                    "games": games_count,
                    "wins": int(wins),
                    "draws": int(draws),
                    "losses": int(losses),
                    "points": int(points),
                    "ppg": ppg,
                    "start_date": period_matches["match_date"].min(),
                    "end_date": period_matches["match_date"].max(),
                }
            )

    return pd.DataFrame(results)



def prepare_g08_same_opponents_comparison(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Calcula a comparação entre Renato Gaúcho e Pedro Emanuel
    contra os mesmos 14 adversários no Campeonato Brasileiro.

    Utiliza exclusivamente partidas finalizadas e resultados
    do tempo normal.
    """

    from vedviz.validation.schemas import validate_g08_matches

    matches = validate_g08_matches(dataframe)

    results = []

    for manager in ["Renato Gaúcho", "Pedro Emanuel"]:
        manager_matches = matches[
            matches["vasco_manager"] == manager
        ].copy()

        wins = (
            manager_matches["result_normal_time"] == "WIN"
        ).sum()

        draws = (
            manager_matches["result_normal_time"] == "DRAW"
        ).sum()

        losses = (
            manager_matches["result_normal_time"] == "LOSS"
        ).sum()

        games = len(manager_matches)
        points = (wins * 3) + draws

        goals_for = manager_matches["vasco_score"].sum()
        goals_against = manager_matches["opponent_score"].sum()

        home_games = (
            manager_matches["vasco_side"] == "home"
        ).sum()

        away_games = (
            manager_matches["vasco_side"] == "away"
        ).sum()

        results.append(
            {
                "treinador": manager,
                "jogos": int(games),
                "vitorias": int(wins),
                "empates": int(draws),
                "derrotas": int(losses),
                "pontos": int(points),
                "pontos_por_jogo": points / games,
                "gols_marcados": int(goals_for),
                "gols_sofridos": int(goals_against),
                "saldo_gols": int(goals_for - goals_against),
                "jogos_casa": int(home_games),
                "jogos_fora": int(away_games),
            }
        )

    return pd.DataFrame(results)
