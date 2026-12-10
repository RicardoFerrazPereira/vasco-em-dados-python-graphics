
"""
G01 — Comparação de desempenho dos treinadores.

Barras horizontais de pontos por jogo,
com aproveitamento e quantidade de partidas.
"""

import matplotlib.pyplot as plt
import pandas as pd

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_chart_header
from vedviz.style.colors import RED, WHITE, GRAY, DARK_GRAY
from vedviz.style.fonts import get_body_font


def plot_g01_coach_performance(
    dataframe: pd.DataFrame,
    theme: str = "dark",
):
    """
    Cria o gráfico G01 de comparação de treinadores.

    Parâmetros:
        dataframe: tabela resumida por treinador.
        theme: tema visual ('dark' ou 'light').

    Retorna:
        fig, ax: figura e eixo Matplotlib.
    """

    required_columns = [
        "treinador",
        "jogos",
        "pontos_por_jogo",
        "aproveitamento",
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

    if dataframe.empty:
        raise ValueError(
            "Não existem dados para construir o gráfico."
        )

    data = dataframe.copy()

    data["pontos_por_jogo"] = pd.to_numeric(
        data["pontos_por_jogo"],
        errors="raise",
    )

    data["aproveitamento"] = pd.to_numeric(
        data["aproveitamento"],
        errors="raise",
    )

    if not data["pontos_por_jogo"].between(0, 3).all():
        raise ValueError(
            "Pontos por jogo devem estar entre 0 e 3."
        )

    if not data["aproveitamento"].between(0, 100).all():
        raise ValueError(
            "Aproveitamento deve estar entre 0 e 100."
        )

    data = data.sort_values(
        "pontos_por_jogo",
        ascending=False,
    ).reset_index(drop=True)

    fig, ax = create_figure(theme=theme)

    fig.subplots_adjust(left=0.20)

    add_chart_header(
        fig,
        title="DESEMPENHO DOS TREINADORES",
        subtitle="Pontos por jogo e aproveitamento no Vasco",
    )

    # Cores: destaque, principal e secundária
    colors = [RED, WHITE, GRAY]

    while len(colors) < len(data):
        colors.insert(-1, WHITE)

    colors = colors[:len(data)]

    positions = range(len(data))

    bars = ax.barh(
        positions,
        data["pontos_por_jogo"],
        color=colors,
        height=0.55,
        zorder=3,
    )

    # Identificação dos treinadores e número de jogos
    labels = [
        f"{row.treinador}  ({row.jogos} jogos)"
        for row in data.itertuples()
    ]

    ax.set_yticks(list(positions))
    ax.set_yticklabels(
        labels,
        fontproperties=get_body_font(10, "semibold"),
    )

    ax.invert_yaxis()

    # Escala de pontos por jogo
    ax.set_xlim(0, 3)
    ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5, 3])

    ax.set_xlabel(
        "PONTOS POR JOGO",
        fontproperties=get_body_font(9, "semibold"),
        labelpad=12,
    )

    # Grade e acabamento
    ax.set_axisbelow(True)

    ax.xaxis.grid(
        True,
        color=DARK_GRAY,
        linestyle="--",
        linewidth=0.8,
        alpha=0.8,
    )

    ax.yaxis.grid(False)

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.tick_params(
        axis="both",
        length=0,
        pad=10,
    )

    # Indicadores complementares ao final das barras
    for bar, row in zip(bars, data.itertuples()):
        ax.text(
            bar.get_width() + 0.06,
            bar.get_y() + bar.get_height() / 2,
            (
                f"{row.pontos_por_jogo:.2f}".replace(".", ",")
                + " P/J"
                + "  |  "
                + f"{row.aproveitamento:.1f}".replace(".", ",")
                + "%"
            ),
            va="center",
            ha="left",
            fontproperties=get_body_font(9, "semibold"),
        )

    return fig, ax
