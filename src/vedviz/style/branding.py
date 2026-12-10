
"""
Elementos de identidade visual do Vasco em Dados.

Gerencia o carregamento e a aplicação do logotipo
e do ícone oficial nas visualizações Matplotlib.
"""

from pathlib import Path

from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from PIL import Image

import matplotlib as mpl

from vedviz.style.fonts import get_title_font, get_body_font


# CAMINHOS DA IDENTIDADE VISUAL

PROJECT_ROOT = Path(__file__).resolve().parents[3]

BRANDING_DIR = PROJECT_ROOT / "assets" / "branding"


# ARQUIVOS DE IDENTIDADE VISUAL

LOGOS = {
    "main": "main_logo.png",
    "icon": "logo_icon.png",
}


# CARREGAMENTO DAS IMAGENS

def load_logo(logo_type: str = "main") -> Image.Image:
    """
    Carrega o logotipo ou ícone oficial.

    Args:
        logo_type: 'main' para logo completo ou 'icon' para ícone.

    Returns:
        Imagem PIL em formato RGBA.
    """

    if logo_type not in LOGOS:
        raise ValueError(
            f"Tipo de logo inválido: {logo_type}. "
            "Utilize 'main' ou 'icon'."
        )

    logo_path = BRANDING_DIR / LOGOS[logo_type]

    if not logo_path.exists():
        raise FileNotFoundError(
            f"Arquivo de identidade visual não encontrado: {logo_path}"
        )

    with Image.open(logo_path) as image:
        return image.convert("RGBA")


# INSERÇÃO NO EIXO DO GRÁFICO

def add_logo(
    ax,
    logo_type: str = "icon",
    position: tuple = (0.97, 0.95),
    zoom: float = 0.10,
) -> AnnotationBbox:
    """
    Insere o logotipo ou ícone dentro de um eixo Matplotlib.
    """

    logo = load_logo(logo_type)

    image = OffsetImage(logo, zoom=zoom)

    annotation = AnnotationBbox(
        image,
        position,
        xycoords="axes fraction",
        frameon=False,
        box_alignment=(1, 1),
    )

    ax.add_artist(annotation)

    return annotation


# INSERÇÃO NA FIGURA COMPLETA


def add_figure_logo(
    fig,
    logo_type: str = "main",
    position: tuple = (0.97, 0.96),
    width: float | None = None,
):
    """
    Insere o logotipo ou ícone em uma área própria da figura.

    Args:
        fig: figura Matplotlib.
        logo_type: 'main' para logo completo ou 'icon' para ícone.
        position: posição do canto superior direito da imagem.
        width: largura relativa à figura.

    Returns:
        Eixo Matplotlib utilizado para exibir a identidade visual.
    """

    logo = load_logo(logo_type)

    if width is None:
        width = 0.14 if logo_type == "main" else 0.055

    if width <= 0 or width >= 1:
        raise ValueError("A largura deve ser maior que 0 e menor que 1.")

    figure_width, figure_height = fig.get_size_inches()

    image_ratio = logo.height / logo.width

    height = (
        width
        * figure_width
        / figure_height
        * image_ratio
    )

    right, top = position

    left = right - width
    bottom = top - height

    if left < 0 or bottom < 0 or right > 1 or top > 1:
        raise ValueError(
            "O posicionamento do logotipo ultrapassa os limites da figura."
        )

    logo_ax = fig.add_axes(
        [left, bottom, width, height]
    )

    logo_ax.imshow(logo)

    logo_ax.set_axis_off()

    return logo_ax



def add_chart_header(
    fig,
    title: str,
    subtitle: str | None = None,
    logo_type: str = "main",
):
    """
    Cria um cabeçalho padronizado para os gráficos.

    Args:
        fig: figura Matplotlib.
        title: título principal do gráfico.
        subtitle: subtítulo opcional.
        logo_type: 'main' para logotipo completo ou 'icon'.

    Returns:
        Eixo utilizado para exibir o logotipo.
    """

    if not title.strip():
        raise ValueError("O título do gráfico não pode estar vazio.")

    # RESERVA DO ESPAÇO DO CABEÇALHO
    fig.subplots_adjust(top=0.78)

    # CORES CONFORME O TEMA APLICADO
    text_color = mpl.rcParams["text.color"]

    # TÍTULO PRINCIPAL
    fig.text(
        0.04,
        0.95,
        title,
        fontproperties=get_title_font(26),
        color=text_color,
        ha="left",
        va="top",
    )

    # SUBTÍTULO
    if subtitle:
        fig.text(
            0.04,
            0.89,
            subtitle,
            fontproperties=get_body_font(9, "medium"),
            color=text_color,
            ha="left",
            va="top",
        )

    # LOGOTIPO
    logo_ax = add_figure_logo(
        fig,
        logo_type=logo_type,
        position=(0.97, 0.96),
    )

    return logo_ax


