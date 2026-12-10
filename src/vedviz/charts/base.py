
"""
Funções-base para criação e padronização dos gráficos.

Centraliza dimensões, espaçamentos e acabamento visual
utilizados pela biblioteca Vasco em Dados.
"""

import matplotlib.pyplot as plt

from vedviz.style.theme import apply_theme

import matplotlib as mpl

from vedviz.style.fonts import get_body_font


# CONFIGURAÇÕES PADRÃO

DEFAULT_FIGSIZE = (12.8, 7.2)
DEFAULT_DPI = 120
EXPORT_DPI = 300


# CRIAÇÃO DA FIGURA

def create_figure(
    figsize: tuple = DEFAULT_FIGSIZE,
    theme: str = "dark",
):
    """
    Cria uma figura Matplotlib com configurações padronizadas.

    Args:
        figsize: largura e altura da figura em polegadas.
        theme: tema visual 'dark' ou 'light'.

    Returns:
        Tupla contendo a figura e o eixo principal.
    """

    if len(figsize) != 2 or any(value <= 0 for value in figsize):
        raise ValueError(
            "figsize deve conter largura e altura maiores que zero."
        )

    apply_theme(theme)

    fig, ax = plt.subplots(
        figsize=figsize,
        dpi=DEFAULT_DPI,
    )

    # ESPAÇAMENTO PADRÃO
    fig.subplots_adjust(
        left=0.10,
        right=0.96,
        bottom=0.14,
        top=0.78,
    )

    return fig, ax


# ACABAMENTO DOS EIXOS

def style_axes(
    ax,
    grid_axis: str = "x",
    show_grid: bool = True,
):
    """
    Aplica acabamento minimalista aos eixos do gráfico.

    Args:
        ax: eixo Matplotlib.
        grid_axis: direção das linhas de grade ('x', 'y' ou 'both').
        show_grid: define se as linhas de grade serão exibidas.
    """

    if grid_axis not in ("x", "y", "both"):
        raise ValueError(
            "grid_axis deve ser 'x', 'y' ou 'both'."
        )

    # REMOVE BORDAS SUPERIORES E DIREITAS
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # GRADE DISCRETA
    ax.set_axisbelow(True)

    ax.grid(
        visible=show_grid,
        axis=grid_axis,
        linestyle="--",
        linewidth=0.6,
        alpha=0.35,
    )

    # MANTÉM A APARÊNCIA LIMPA
    ax.tick_params(
        axis="both",
        length=0,
        pad=8,
    )

    return ax


# ACABAMENTO TIPOGRÁFICO

def style_chart_text(
    ax,
    xlabel: str | None = None,
    ylabel: str | None = None,
    show_legend: bool = True,
    legend_loc: str = "best",
):
    """
    Padroniza textos, rótulos e legendas dos gráficos.

    Args:
        ax: eixo Matplotlib.
        xlabel: texto do eixo horizontal.
        ylabel: texto do eixo vertical.
        show_legend: define se a legenda será exibida.
        legend_loc: posição da legenda.

    Returns:
        Eixo Matplotlib formatado.
    """

    text_color = mpl.rcParams["text.color"]

    # RÓTULOS DOS EIXOS
    if xlabel:
        ax.set_xlabel(
            xlabel,
            fontproperties=get_body_font(10, "medium"),
            color=text_color,
            labelpad=10,
        )

    if ylabel:
        ax.set_ylabel(
            ylabel,
            fontproperties=get_body_font(10, "medium"),
            color=text_color,
            labelpad=10,
        )

    # TIPOGRAFIA DOS MARCADORES
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontproperties(get_body_font(9, "regular"))
        label.set_color(text_color)

    # CONFIGURAÇÃO DA LEGENDA
    handles, labels = ax.get_legend_handles_labels()

    if show_legend and handles:
        legend = ax.legend(
            loc=legend_loc,
            frameon=False,
            prop=get_body_font(9, "medium"),
        )

        for text in legend.get_texts():
            text.set_color(text_color)

    elif ax.get_legend() is not None:
        ax.get_legend().remove()

    return ax

