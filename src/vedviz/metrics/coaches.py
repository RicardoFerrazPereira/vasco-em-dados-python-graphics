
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

