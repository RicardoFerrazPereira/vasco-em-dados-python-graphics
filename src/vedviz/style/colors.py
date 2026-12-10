
"""
Paleta de cores oficial do Vasco em Dados.

Centraliza as cores institucionais e as cores auxiliares
utilizadas nas visualizações estatísticas.
"""

# ============================================================
# CORES INSTITUCIONAIS
# ============================================================

BLACK = "#0A0A0A"
WHITE = "#FFFFFF"
RED = "#C00000"


# ============================================================
# CORES NEUTRAS
# ============================================================

DARK_GRAY = "#262626"
GRAY = "#808080"
LIGHT_GRAY = "#D9D9D9"
OFF_WHITE = "#F2F2F2"


# ============================================================
# CORES DE DESEMPENHO
# ============================================================

SUCCESS = "#2E8B57"
WARNING = "#E6A700"
DANGER = "#C00000"
NEUTRAL = "#808080"


# ============================================================
# CORES PARA GRÁFICOS
# ============================================================

PRIMARY = RED
SECONDARY = WHITE
ACCENT = RED

BACKGROUND_DARK = BLACK
BACKGROUND_LIGHT = WHITE

TEXT_DARK = WHITE
TEXT_LIGHT = BLACK


# ============================================================
# PALETAS
# ============================================================

BRAND_PALETTE = [
    BLACK,
    WHITE,
    RED,
]

PERFORMANCE_PALETTE = [
    SUCCESS,
    WARNING,
    DANGER,
]

NEUTRAL_PALETTE = [
    DARK_GRAY,
    GRAY,
    LIGHT_GRAY,
    OFF_WHITE,
]


# ============================================================
# CORES DE COMPARAÇÃO
# ============================================================

COMPARISON_COLORS = {
    "vasco": RED,
    "opponent": GRAY,
    "highlight": WHITE,
}



# PALETA PADRÃO DOS GRÁFICOS

CHART_PALETTE = {
    "primary": WHITE,
    "secondary": GRAY,
    "highlight": RED,
    "background": BLACK,
    "grid": DARK_GRAY,
    "text": WHITE,
}


# GERAÇÃO AUTOMÁTICA DE CORES


def get_chart_colors(
    n: int,
    highlight_index: int | None = None,
    secondary_indices: list[int] | None = None,
) -> list[str]:
    """
    Gera cores padronizadas para os elementos dos gráficos.

    Distribuição padrão:
        Branco: elementos principais.
        Vermelho: destaque.
        Cinza: elemento secundário.

    Args:
        n: quantidade de elementos.
        highlight_index: posição do destaque em vermelho.
        secondary_indices: posições dos elementos em cinza.

    Returns:
        Lista de cores na ordem dos elementos.
    """

    if n <= 0:
        raise ValueError(
            "A quantidade de elementos deve ser maior que zero."
        )

    if highlight_index is not None and not 0 <= highlight_index < n:
        raise ValueError("highlight_index fora do intervalo permitido.")

    if secondary_indices is None:
        secondary_indices = []

    if any(index < 0 or index >= n for index in secondary_indices):
        raise ValueError("Um ou mais índices secundários são inválidos.")

    if highlight_index in secondary_indices:
        raise ValueError(
            "O elemento destacado não pode ser também secundário."
        )

    # TODOS OS ELEMENTOS COMEÇAM EM BRANCO
    chart_colors = [CHART_PALETTE["primary"]] * n

    # DESTAQUE EM VERMELHO
    if highlight_index is not None:
        chart_colors[highlight_index] = CHART_PALETTE["highlight"]

    # ELEMENTOS SECUNDÁRIOS EM CINZA
    for index in secondary_indices:
        chart_colors[index] = CHART_PALETTE["secondary"]

    return chart_colors
