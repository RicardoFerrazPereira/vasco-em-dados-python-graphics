import matplotlib.pyplot as plt
import numpy as np

from vedviz.charts.base import create_figure
from vedviz.style.colors import RED, GRAY, WHITE
from vedviz.style.branding import add_chart_header


def plot_g02_coach_goals(
    dataframe,
    title="GOLS MARCADOS E SOFRIDOS POR JOGO",
    subtitle="Comparação do desempenho ofensivo e defensivo dos treinadores",
):
    """
    G02 — Gols marcados e sofridos por jogo.

    Exibe:
    - Gols marcados por jogo;
    - Gols sofridos por jogo;
    - Quantidade de partidas por treinador.
    """

    required_columns = [
        "treinador",
        "jogos",
        "gols_marcados_por_jogo",
        "gols_sofridos_por_jogo",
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

    df = dataframe.copy()

    if df.empty:
        raise ValueError("Não existem dados para gerar o gráfico.")

    # df = df.sort_values(
    #     "treinador",
    #     ascending=True,
    # )

    treinadores = df["treinador"].tolist()
    gols_marcados = df["gols_marcados_por_jogo"].to_numpy()
    gols_sofridos = df["gols_sofridos_por_jogo"].to_numpy()
    jogos = df["jogos"].to_numpy()

    y = np.arange(len(treinadores))
    bar_height = 0.32

    fig, ax = create_figure(figsize=(12.8, 7.2))

    add_chart_header(
        fig,
        title=title,
        subtitle=subtitle,
    )

    barras_marcados = ax.barh(
        y + bar_height / 2,
        gols_marcados,
        height=bar_height,
        color=RED,
        label="Gols marcados por jogo",
    )

    barras_sofridos = ax.barh(
        y - bar_height / 2,
        gols_sofridos,
        height=bar_height,
        color=WHITE,
        label="Gols sofridos por jogo",
    )

    for i, barra in enumerate(barras_marcados):
        valor = barra.get_width()

        ax.text(
            valor + 0.025,
            barra.get_y() + barra.get_height() / 2,
            f"{valor:.2f}",
            va="center",
            ha="left",
        )

    for barra in barras_sofridos:
        valor = barra.get_width()

        ax.text(
            valor + 0.025,
            barra.get_y() + barra.get_height() / 2,
            f"{valor:.2f}",
            va="center",
            ha="left",
        )

    ax.set_yticks(y)
    ax.set_yticklabels(treinadores)

    ax.set_xlim(0, 2.0)

    ax.set_xlabel("Gols por jogo")

    ax.legend(
        loc="lower right",
        frameon=False,
    )

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.25,
    )

    ax.set_axisbelow(True)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    for i, treinador in enumerate(treinadores):
        ax.text(
            1.98,
            y[i],
            f"{jogos[i]} jogos",
            ha="right",
            va="center",
            fontsize=9,
            color="white",
            transform=ax.get_yaxis_transform(),
        )

    fig.subplots_adjust(
        left=0.25,
        right=0.96,
    )

    return fig, ax