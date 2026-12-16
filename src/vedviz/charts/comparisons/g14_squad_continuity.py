
"""
G14 — Continuidade e renovação do elenco
na transição de Renato Gaúcho para Pedro Emanuel.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_figure_logo


# PALETA ESPECÍFICA DO G14

RENATO_COLOR = "#64748B"
PEDRO_COLOR = "#C00000"

BACKGROUND = "#0A0A0A"
WHITE = "#FFFFFF"
LIGHT_GRAY = "#D9D9D9"
DARK_GRAY = "#262626"


def create_g14_squad_continuity_chart(data):
    """
    Cria o gráfico de continuidade e renovação do elenco.

    Parâmetros
    ----------
    data : dict
        Resultado de prepare_g14_squad_continuity().

    Retorna
    -------
    matplotlib.figure.Figure
    """

    required_keys = [
        "summary",
        "starting_xi",
    ]

    missing = [
        key for key in required_keys
        if key not in data
    ]

    if missing:
        raise ValueError(
            f"Informações ausentes para o G14: {missing}"
        )

    summary = data["summary"]

    required_indicators = [
        "jogadores_renato",
        "jogadores_pedro",
        "jogadores_comuns",
        "exclusivos_renato",
        "exclusivos_pedro",
        "continuidade_pct",
        "titulares_em_comum",
        "mesma_escalacao",
    ]

    missing_indicators = [
        key for key in required_indicators
        if key not in summary
    ]

    if missing_indicators:
        raise ValueError(
            f"Indicadores ausentes no G14: {missing_indicators}"
        )

    if len(data["starting_xi"]) != 11:
        raise ValueError(
            "O G14 exige uma escalação titular com 11 jogadores."
        )

    # VALORES PRINCIPAIS

    renato_total = int(summary["jogadores_renato"])
    pedro_total = int(summary["jogadores_pedro"])

    shared = int(summary["jogadores_comuns"])
    renato_only = int(summary["exclusivos_renato"])
    pedro_only = int(summary["exclusivos_pedro"])

    continuity = float(summary["continuidade_pct"])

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
        0.92,
        "CONTINUIDADE E RENOVAÇÃO DO ELENCO",
        fontsize=27,
        fontfamily="Bebas Neue",
        fontweight="normal",
        color=WHITE,
        ha="left",
    )

    fig.text(
        0.071,
        0.865,
        "RENATO GAÚCHO → PEDRO EMANUEL",
        fontsize=14,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="left",
    )

    fig.text(
        0.071,
        0.825,
        "JOGADORES UTILIZADOS NOS DOIS PERÍODOS",
        fontsize=9,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    # TOTAL DE JOGADORES POR TREINADOR

    fig.text(
        0.29,
        0.755,
        f"{renato_total}",
        fontsize=24,
        fontfamily="Bebas Neue",
        color=RENATO_COLOR,
        ha="center",
    )

    fig.text(
        0.29,
        0.715,
        "RENATO",
        fontsize=9,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="center",
    )

    fig.text(
        0.71,
        0.755,
        f"{pedro_total}",
        fontsize=24,
        fontfamily="Bebas Neue",
        color=PEDRO_COLOR,
        ha="center",
    )

    fig.text(
        0.71,
        0.715,
        "PEDRO",
        fontsize=9,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="center",
    )

    # DIAGRAMA DE INTERSEÇÃO

    venn_ax = fig.add_axes([0.08, 0.29, 0.80, 0.46])

    venn_ax.set_xlim(-0.05, 1.05)
    venn_ax.set_ylim(0, 1)
    venn_ax.set_aspect("equal")
    venn_ax.axis("off")
    venn_ax.set_facecolor(BACKGROUND)

    left_circle = Circle(
        (0.30, 0.52),
        0.32,
        facecolor=RENATO_COLOR,
        edgecolor=RENATO_COLOR,
        linewidth=2,
        alpha=0.72,
    )

    right_circle = Circle(
        (0.70, 0.52),
        0.32,
        facecolor=PEDRO_COLOR,
        edgecolor=PEDRO_COLOR,
        linewidth=2,
        alpha=0.72,
    )

    venn_ax.add_patch(left_circle)
    venn_ax.add_patch(right_circle)

    # JOGADORES EXCLUSIVOS DE RENATO

    venn_ax.text(
        0.245,
        0.55,
        str(renato_only),
        fontsize=29,
        fontfamily="Bebas Neue",
        color=WHITE,
        ha="center",
        va="center",
    )

    venn_ax.text(
        0.245,
        0.43,
        "EXCLUSIVOS",
        fontsize=7,
        fontfamily="Montserrat",
        fontweight="bold",
        color=WHITE,
        ha="center",
    )

    # JOGADORES COMPARTILHADOS

    venn_ax.text(
        0.50,
        0.55,
        str(shared),
        fontsize=34,
        fontfamily="Bebas Neue",
        color=WHITE,
        ha="center",
        va="center",
    )

    venn_ax.text(
        0.50,
        0.43,
        "EM COMUM",
        fontsize=8,
        fontfamily="Montserrat",
        fontweight="bold",
        color=WHITE,
        ha="center",
    )

    # JOGADORES EXCLUSIVOS DE PEDRO

    venn_ax.text(
        0.755,
        0.55,
        str(pedro_only),
        fontsize=29,
        fontfamily="Bebas Neue",
        color=WHITE,
        ha="center",
        va="center",
    )

    venn_ax.text(
        0.755,
        0.43,
        "EXCLUSIVOS",
        fontsize=7,
        fontfamily="Montserrat",
        fontweight="bold",
        color=WHITE,
        ha="center",
    )

    # INDICADOR DE CONTINUIDADE

    fig.text(
        0.88,
        0.59,
        f"{continuity:.1f}%".replace(".", ","),
        fontsize=27,
        fontfamily="Bebas Neue",
        color=WHITE,
        ha="center",
    )

    fig.text(
        0.88,
        0.545,
        "CONTINUIDADE",
        fontsize=8,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="center",
    )

    fig.text(
        0.88,
        0.515,
        "DO ELENCO",
        fontsize=8,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="center",
    )

    # DIVISÓRIA

    fig.add_artist(
        plt.Line2D(
            [0.07, 0.93],
            [0.285, 0.285],
            transform=fig.transFigure,
            color=DARK_GRAY,
            linewidth=1,
        )
    )

    # CONTINUIDADE DA ESCALAÇÃO TITULAR

    same_xi = bool(summary["mesma_escalacao"])
    common_xi = int(summary["titulares_em_comum"])

    fig.text(
        0.07,
        0.235,
        "CONTINUIDADE NA ESCALAÇÃO TITULAR",
        fontsize=11,
        fontfamily="Montserrat",
        fontweight="bold",
        color=WHITE,
        ha="left",
    )

    xi_color = WHITE if same_xi else LIGHT_GRAY

    fig.text(
        0.89,
        0.225,
        f"{common_xi}/11",
        fontsize=24,
        fontfamily="Bebas Neue",
        color=xi_color,
        ha="center",
    )

    # NOMES DOS 11 TITULARES

    players = (
        data["starting_xi"]["player_name"]
        .astype(str)
        .tolist()
    )

    first_row = players[:6]
    second_row = players[6:]

    fig.text(
        0.07,
        0.165,
        "  •  ".join(first_row),
        fontsize=8,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    fig.text(
        0.07,
        0.125,
        "  •  ".join(second_row),
        fontsize=8,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    # OBSERVAÇÃO METODOLÓGICA

    fig.text(
        0.07,
        0.065,
        "Participação identificada por player_id e presença efetiva em campo.",
        fontsize=7,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    # LOGO OFICIAL

    add_figure_logo(fig)

    return fig
