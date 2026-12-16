
"""
G08 — Comparação entre Renato Gaúcho e Pedro Emanuel
contra os mesmos 14 adversários no Brasileirão.
"""

import matplotlib.pyplot as plt
import numpy as np

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_figure_logo


# PALETA ESPECÍFICA DO G08

RENATO_COLOR = "#64748B"
PEDRO_COLOR = "#C00000"

BACKGROUND = "#0A0A0A"
WHITE = "#FFFFFF"
LIGHT_GRAY = "#D9D9D9"
DARK_GRAY = "#262626"


def create_g08_same_opponents_chart(
    comparison,
):
    """
    Cria o gráfico de comparação direta do G08.

    Parâmetros
    ----------
    comparison : pandas.DataFrame
        Resultado da função
        prepare_g08_same_opponents_comparison().

    Retorna
    -------
    matplotlib.figure.Figure
    """

    required_columns = [
        "treinador",
        "jogos",
        "pontos",
        "pontos_por_jogo",
        "gols_marcados",
        "gols_sofridos",
        "saldo_gols",
    ]

    missing = [
        column
        for column in required_columns
        if column not in comparison.columns
    ]

    if missing:
        raise ValueError(
            f"Colunas ausentes para o G08: {missing}"
        )

    managers = comparison.set_index("treinador")

    expected_managers = [
        "Renato Gaúcho",
        "Pedro Emanuel",
    ]

    if not all(
        manager in managers.index
        for manager in expected_managers
    ):
        raise ValueError(
            "O G08 exige Renato Gaúcho e Pedro Emanuel."
        )

    renato = managers.loc["Renato Gaúcho"]
    pedro = managers.loc["Pedro Emanuel"]

    renato_ppg = float(renato["pontos_por_jogo"])
    pedro_ppg = float(pedro["pontos_por_jogo"])

    difference = pedro_ppg - renato_ppg

    # FIGURA PRINCIPAL — 16:9

    fig, base_ax = create_figure(
        figsize=(12.8, 7.2),
        theme="dark",
    )

    base_ax.remove()

    fig.patch.set_facecolor(BACKGROUND)

    # TÍTULO

    fig.text(
        0.07,
        0.91,
        "COMPARAÇÃO DIRETA",
        fontsize=29,
        fontfamily="Bebas Neue",
        fontweight="normal",
        color=WHITE,
        ha="left",
    )

    fig.text(
        0.071,
        0.855,
        "RENATO GAÚCHO X PEDRO EMANUEL",
        fontsize=15,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="left",
    )

    fig.text(
        0.071,
        0.815,
        "DESEMPENHO CONTRA OS MESMOS 14 ADVERSÁRIOS"
        " | BRASILEIRÃO 2026",
        fontsize=9,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    # GRÁFICO DE BARRAS HORIZONTAIS

    ax = fig.add_axes(
        [0.13, 0.43, 0.73, 0.31]
    )

    ax.set_facecolor(BACKGROUND)

    positions = np.array([1, 0])

    values = [
        renato_ppg,
        pedro_ppg,
    ]

    colors = [
        RENATO_COLOR,
        PEDRO_COLOR,
    ]

    bars = ax.barh(
        positions,
        values,
        height=0.42,
        color=colors,
        edgecolor="none",
        zorder=3,
    )

    ax.set_xlim(0, 3)

    ax.set_yticks(positions)
    ax.set_yticklabels(
        [
            "RENATO GAÚCHO",
            "PEDRO EMANUEL",
        ],
        fontfamily="Montserrat",
        fontsize=11,
        fontweight="bold",
        color=WHITE,
    )

    ax.set_xticks(
        [0, 0.5, 1, 1.5, 2, 2.5, 3]
    )

    ax.tick_params(
        axis="x",
        colors=LIGHT_GRAY,
        labelsize=9,
        length=0,
        pad=9,
    )

    ax.tick_params(
        axis="y",
        length=0,
        pad=12,
    )

    ax.grid(
        axis="x",
        color=DARK_GRAY,
        linewidth=0.8,
        zorder=0,
    )

    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_xlabel(
        "PONTOS POR JOGO",
        fontsize=9,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        labelpad=12,
    )

    # VALORES AO FINAL DAS BARRAS

    for bar, value in zip(bars, values):
        ax.text(
            value + 0.07,
            bar.get_y() + bar.get_height() / 2,
            f"{value:.2f}".replace(".", ","),
            va="center",
            ha="left",
            fontsize=14,
            fontfamily="Montserrat",
            fontweight="bold",
            color=WHITE,
        )

    # DESTAQUE DA DIFERENÇA

    fig.text(
        0.89,
        0.61,
        f"+{difference:.2f}".replace(".", ","),
        fontsize=27,
        fontfamily="Bebas Neue",
        fontweight="normal",
        color=PEDRO_COLOR,
        ha="center",
    )

    fig.text(
        0.89,
        0.565,
        "PPG",
        fontsize=9,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="center",
    )

    # LINHA DIVISÓRIA

    fig.add_artist(
        plt.Line2D(
            [0.07, 0.93],
            [0.365, 0.365],
            transform=fig.transFigure,
            color=DARK_GRAY,
            linewidth=1,
        )
    )

    # TABELA COMPARATIVA

    columns = [
        {
            "label": "INDICADOR",
            "x": 0.10,
            "width": 0.24,
        },
        {
            "label": "RENATO",
            "x": 0.51,
            "width": 0.16,
        },
        {
            "label": "PEDRO",
            "x": 0.77,
            "width": 0.16,
        },
    ]

    header_y = 0.305

    for column in columns:
        fig.text(
            column["x"],
            header_y,
            column["label"],
            fontsize=9,
            fontfamily="Montserrat",
            fontweight="bold",
            color=LIGHT_GRAY,
            ha="left" if column["label"] == "INDICADOR" else "center",
        )

    indicators = [
        ("PONTOS", "pontos", "int"),
        ("GOLS MARCADOS", "gols_marcados", "int"),
        ("GOLS SOFRIDOS", "gols_sofridos", "int"),
        ("SALDO DE GOLS", "saldo_gols", "signed"),
    ]

    row_positions = [
        0.255,
        0.205,
        0.155,
        0.105,
    ]

    for (label, key, value_type), y in zip(
        indicators,
        row_positions,
    ):
        renato_value = renato[key]
        pedro_value = pedro[key]

        if value_type == "signed":
            renato_text = f"{int(renato_value):+d}"
            pedro_text = f"{int(pedro_value):+d}"
        else:
            renato_text = str(int(renato_value))
            pedro_text = str(int(pedro_value))

        fig.text(
            0.10,
            y,
            label,
            fontsize=10,
            fontfamily="Montserrat",
            color=WHITE,
            ha="left",
        )

        fig.text(
            0.51,
            y,
            renato_text,
            fontsize=11,
            fontfamily="Montserrat",
            fontweight="bold",
            color=RENATO_COLOR,
            ha="center",
        )

        fig.text(
            0.77,
            y,
            pedro_text,
            fontsize=11,
            fontfamily="Montserrat",
            fontweight="bold",
            color=PEDRO_COLOR,
            ha="center",
        )

    # IDENTIFICAÇÃO DOS JOGOS

    fig.text(
        0.10,
        0.045,
        "14 JOGOS PARA CADA TREINADOR",
        fontsize=9,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="left",
    )

    # LOGO OFICIAL DO VASCO EM DADOS

    add_figure_logo(fig)

    return fig
