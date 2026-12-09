
"""
Gerenciamento das fontes tipográficas do Vasco em Dados.

Carrega as fontes locais do projeto e disponibiliza
configurações tipográficas para os gráficos.
"""

from pathlib import Path

import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.font_manager import FontProperties


# CAMINHO DAS FONTES

PROJECT_ROOT = Path(__file__).resolve().parents[3]
FONTS_DIR = PROJECT_ROOT / "assets" / "fonts"


# ARQUIVOS DE FONTES

FONT_FILES = {
    "bebas": "BebasNeue-Regular.ttf",
    "regular": "Montserrat-Regular.ttf",
    "medium": "Montserrat-Medium.ttf",
    "semibold": "Montserrat-SemiBold.ttf",
    "bold": "Montserrat-Bold.ttf",
}


# REGISTRO DAS FONTES

def register_fonts() -> dict:
    """
    Registra as fontes locais no Matplotlib.

    Returns:
        Dicionário com os caminhos das fontes registradas.
    """

    registered_fonts = {}

    for font_key, filename in FONT_FILES.items():
        font_path = FONTS_DIR / filename

        if not font_path.exists():
            raise FileNotFoundError(
                f"Fonte não encontrada: {font_path}"
            )

        font_manager.fontManager.addfont(str(font_path))

        registered_fonts[font_key] = font_path

    return registered_fonts


# CONFIGURAÇÃO GLOBAL

def configure_fonts() -> None:
    """
    Configura Montserrat como fonte padrão do Matplotlib.
    """

    register_fonts()

    mpl.rcParams["font.family"] = "Montserrat"
    mpl.rcParams["font.size"] = 10

    mpl.rcParams["axes.labelsize"] = 10
    mpl.rcParams["axes.labelweight"] = "medium"

    mpl.rcParams["xtick.labelsize"] = 9
    mpl.rcParams["ytick.labelsize"] = 9

    mpl.rcParams["legend.fontsize"] = 9
    mpl.rcParams["figure.titlesize"] = 20


# PROPRIEDADES TIPOGRÁFICAS

def get_title_font(size: int = 22) -> FontProperties:
    """
    Retorna Bebas Neue para títulos dos gráficos.
    """

    return FontProperties(
        fname=str(FONTS_DIR / FONT_FILES["bebas"]),
        size=size,
    )


def get_body_font(
    size: int = 10,
    weight: str = "regular",
) -> FontProperties:
    """
    Retorna Montserrat com o peso solicitado.

    Pesos disponíveis:
        regular, medium, semibold, bold
    """

    if weight not in ("regular", "medium", "semibold", "bold"):
        raise ValueError(
            f"Peso inválido: {weight}. "
            "Use regular, medium, semibold ou bold."
        )

    return FontProperties(
        fname=str(FONTS_DIR / FONT_FILES[weight]),
        size=size,
    )
