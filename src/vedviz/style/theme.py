
"""
Temas visuais oficiais do Vasco em Dados.

Disponibiliza configurações Dark e Light para os gráficos.
"""

import matplotlib as mpl

from vedviz.style import colors
from vedviz.style.fonts import configure_fonts


# CONFIGURAÇÕES DOS TEMAS

THEMES = {
    "dark": {
        "figure.facecolor": colors.BLACK,
        "axes.facecolor": colors.BLACK,
        "savefig.facecolor": colors.BLACK,

        "text.color": colors.WHITE,
        "axes.labelcolor": colors.WHITE,
        "xtick.color": colors.WHITE,
        "ytick.color": colors.WHITE,

        "axes.edgecolor": colors.DARK_GRAY,
        "grid.color": colors.DARK_GRAY,

        "axes.titlecolor": colors.WHITE,
        "figure.edgecolor": colors.BLACK,
    },

    "light": {
        "figure.facecolor": colors.WHITE,
        "axes.facecolor": colors.WHITE,
        "savefig.facecolor": colors.WHITE,

        "text.color": colors.BLACK,
        "axes.labelcolor": colors.BLACK,
        "xtick.color": colors.BLACK,
        "ytick.color": colors.BLACK,

        "axes.edgecolor": colors.LIGHT_GRAY,
        "grid.color": colors.LIGHT_GRAY,

        "axes.titlecolor": colors.BLACK,
        "figure.edgecolor": colors.WHITE,
    },
}


# APLICAÇÃO DO TEMA

def apply_theme(theme: str = "dark") -> None:
    """
    Aplica um dos temas oficiais do Vasco em Dados.

    Args:
        theme: 'dark' ou 'light'.
    """

    if theme not in THEMES:
        raise ValueError(
            f"Tema inválido: {theme}. "
            "Utilize 'dark' ou 'light'."
        )

    configure_fonts()

    mpl.rcParams.update(THEMES[theme])

    mpl.rcParams["axes.grid"] = True
    mpl.rcParams["axes.axisbelow"] = True

    mpl.rcParams["grid.linestyle"] = "--"
    mpl.rcParams["grid.linewidth"] = 0.6
    mpl.rcParams["grid.alpha"] = 0.5

    mpl.rcParams["axes.spines.top"] = False
    mpl.rcParams["axes.spines.right"] = False

    mpl.rcParams["axes.titleweight"] = "bold"
    mpl.rcParams["axes.labelweight"] = "medium"

    mpl.rcParams["figure.dpi"] = 120
    mpl.rcParams["savefig.dpi"] = 300

    mpl.rcParams["savefig.bbox"] = "tight"
