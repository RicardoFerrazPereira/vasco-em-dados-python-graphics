
import pandas as pd
import matplotlib.pyplot as plt

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_chart_header
from vedviz.style.colors import RED, WHITE


def plot_g04_defensive_consistency(
    dataframe: pd.DataFrame,
):
    required_columns = [
        "vasco_manager",
        "games",
        "clean_sheet_pct",
        "conceding_2plus_pct",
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

    if (dataframe["games"] <= 0).any():
        raise ValueError("A quantidade de jogos deve ser positiva.")

    if (
        (dataframe["clean_sheet_pct"] < 0)
        | (dataframe["clean_sheet_pct"] > 100)
    ).any():
        raise ValueError("Percentuais de clean sheets inválidos.")

    if (
        (dataframe["conceding_2plus_pct"] < 0)
        | (dataframe["conceding_2plus_pct"] > 100)
    ).any():
        raise ValueError("Percentuais de gols sofridos inválidos.")

    ordem = [
        "Pedro Emanuel",
        "Fernando Diniz",
        "Renato Gaúcho",
    ]

    df = dataframe.copy()

    df["vasco_manager"] = pd.Categorical(
        df["vasco_manager"],
        categories=ordem,
        ordered=True,
    )

    df = df.sort_values("vasco_manager")

    fig, ax = create_figure(figsize=(12.8, 7.2))

    y = range(len(df))
    bar_height = 0.32

    clean_sheets = df["clean_sheet_pct"]
    conceding_2plus = df["conceding_2plus_pct"]

    bars_clean = ax.barh(
        [pos - bar_height / 2 for pos in y],
        clean_sheets,
        height=bar_height,
        color=RED,
        label="Jogos sem sofrer gols",
    )

    bars_conceded = ax.barh(
        [pos + bar_height / 2 for pos in y],
        conceding_2plus,
        height=bar_height,
        color=WHITE,
        label="Jogos sofrendo 2+ gols",
    )

    ax.set_yticks(list(y))
    ax.set_yticklabels(df["vasco_manager"])

    ax.set_xlim(0, 50)
    ax.set_xticks(range(0, 51, 10))
    ax.set_xticklabels(
        [f"{valor}%" for valor in range(0, 51, 10)]
    )

    ax.invert_yaxis()

    for bars in [bars_clean, bars_conceded]:
        for bar in bars:
            valor = bar.get_width()

            ax.text(
                valor + 0.7,
                bar.get_y() + bar.get_height() / 2,
                f"{valor:.1f}%",
                va="center",
                ha="left",
                fontsize=10,
            )

    for pos, jogos in zip(y, df["games"]):
        ax.text(
            50.8,
            pos,
            f"n = {jogos}",
            va="center",
            ha="left",
            fontsize=9,
            color=WHITE,
        )

    ax.set_ylim(len(df) - 0.5, -0.5)

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.16),
        frameon=False,
        ncol=2,
    )

    ax.set_xlabel("Percentual de partidas")
    ax.set_ylabel("")

    add_chart_header(
        fig,
        title="CONSISTÊNCIA DEFENSIVA",
        subtitle=(
            "Percentual de jogos sem sofrer gols "
            "e de jogos sofrendo 2 ou mais gols"
        ),
    )

    fig.subplots_adjust(
        left=0.25,
        right=0.88,
        bottom=0.22,
        top=0.78,
    )

    return fig, ax
