
"""
G09 — Integração dos cinco reforços
durante a passagem de Pedro Emanuel.
"""

import matplotlib.pyplot as plt

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_figure_logo


RED = "#C00000"
BACKGROUND = "#0A0A0A"
WHITE = "#FFFFFF"
LIGHT_GRAY = "#D9D9D9"
DARK_GRAY = "#262626"


def create_g09_reinforcements_chart(data):
    """
    Cria o gráfico de evolução da integração dos cinco reforços.

    Parâmetros
    ----------
    data : dict
        Resultado de prepare_g09_reinforcements_integration().

    Retorna
    -------
    matplotlib.figure.Figure
    """

    if "summary" not in data:
        raise ValueError("Informações ausentes para o G09.")

    summary = data["summary"]

    required_blocks = ["B1", "B2", "B3"]

    for block in required_blocks:
        if block not in summary:
            raise ValueError(f"Bloco ausente no G09: {block}")

    # Extrair indicadores
    percentages = [
        float(summary[b]["participacao_minutos_pct"])
        for b in required_blocks
    ]

    minutes = [
        int(summary[b]["minutos_reforcos"])
        for b in required_blocks
    ]

    starters = [
        int(summary[b]["titularidades"])
        for b in required_blocks
    ]

    possible_starters = [
        int(summary[b]["vagas_titulares"])
        for b in required_blocks
    ]

    # Criar figura
    fig, base_ax = create_figure(
        figsize=(12.8, 7.2),
        theme="dark",
    )

    base_ax.remove()
    fig.patch.set_facecolor(BACKGROUND)

    # Título
    fig.text(
        0.07, 0.92,
        "INTEGRAÇÃO DOS CINCO REFORÇOS",
        fontsize=27,
        fontfamily="Bebas Neue",
        color=WHITE,
        ha="left",
    )

    fig.text(
        0.071, 0.865,
        "EVOLUÇÃO DA PARTICIPAÇÃO NA EQUIPE",
        fontsize=14,
        fontfamily="Montserrat",
        fontweight="bold",
        color=LIGHT_GRAY,
        ha="left",
    )

    fig.text(
        0.071, 0.825,
        "PASSAGEM DE PEDRO EMANUEL  |  34 PARTIDAS",
        fontsize=9,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    # Gráfico principal
    ax = fig.add_axes([0.12, 0.34, 0.78, 0.43])

    ax.set_facecolor(BACKGROUND)

    x_positions = [0, 1, 2]

    bars = ax.bar(
        x_positions,
        percentages,
        width=0.48,
        color=RED,
        edgecolor=RED,
        linewidth=0,
        zorder=3,
    )

    ax.set_ylim(0, 40)
    ax.set_xlim(-0.55, 2.55)

    ax.set_xticks(x_positions)
    ax.set_xticklabels(
        required_blocks,
        fontfamily="Montserrat",
        fontsize=11,
        fontweight="bold",
        color=WHITE,
    )

    ax.set_yticks([0, 10, 20, 30, 40])
    ax.set_yticklabels(
        ["0%", "10%", "20%", "30%", "40%"],
        fontfamily="Montserrat",
        fontsize=8,
        color=LIGHT_GRAY,
    )

    ax.grid(
        axis="y",
        color=DARK_GRAY,
        linewidth=0.8,
        zorder=0,
    )

    ax.tick_params(axis="both", length=0, pad=10)

    for spine in ax.spines.values():
        spine.set_visible(False)

    # Rótulos de percentual e minutos
    for i, bar in enumerate(bars):
        value = percentages[i]

        label_y = value + 2.0 if value > 0 else 2.0

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            label_y,
            f"{value:.1f}%".replace(".", ","),
            ha="center",
            va="bottom",
            fontsize=18,
            fontfamily="Bebas Neue",
            color=WHITE,
            clip_on=False,
        )

        minutes_label = f"{minutes[i]:,}".replace(",", ".")

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            label_y - 1.5,
            f"{minutes_label} MIN",
            ha="center",
            va="bottom",
            fontsize=7,
            fontfamily="Montserrat",
            color=LIGHT_GRAY,
            clip_on=False,
        )

    # Faixa complementar de titularidades
    fig.add_artist(
        plt.Line2D(
            [0.07, 0.93],
            [0.265, 0.265],
            transform=fig.transFigure,
            color=DARK_GRAY,
            linewidth=1,
        )
    )

    fig.text(
        0.07, 0.215,
        "PARTICIPAÇÃO NAS TITULARIDADES",
        fontsize=10,
        fontfamily="Montserrat",
        fontweight="bold",
        color=WHITE,
        ha="left",
    )

    centers = [0.27, 0.55, 0.83]

    for i, block in enumerate(required_blocks):
        fig.text(
            centers[i], 0.155,
            f"{starters[i]}/{possible_starters[i]}",
            fontsize=23,
            fontfamily="Bebas Neue",
            color=WHITE,
            ha="center",
        )

        fig.text(
            centers[i], 0.115,
            block,
            fontsize=8,
            fontfamily="Montserrat",
            fontweight="bold",
            color=LIGHT_GRAY,
            ha="center",
        )

    # Rodapé metodológico
    fig.text(
        0.07, 0.055,
        "Participação nos minutos e titularidades dos cinco jogadores selecionados.",
        fontsize=7,
        fontfamily="Montserrat",
        color=LIGHT_GRAY,
        ha="left",
    )

    add_figure_logo(fig)

    return fig
