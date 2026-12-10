
"""
Funções de exportação dos gráficos da biblioteca Vasco em Dados.

Permite salvar visualizações em formatos PNG e SVG,
com configurações padronizadas de qualidade.
"""

from pathlib import Path

# CAMINHOS DO PROJETO

PROJECT_ROOT = Path(__file__).resolve().parents[3]

OUTPUT_DIR = PROJECT_ROOT / "output"

PNG_DIR = OUTPUT_DIR / "png"
SVG_DIR = OUTPUT_DIR / "svg"


# CONFIGURAÇÕES DE EXPORTAÇÃO

EXPORT_DPI = 300


# EXPORTAÇÃO DOS GRÁFICOS

def save_chart(
    fig,
    filename: str,
    formats: tuple = ("png", "svg"),
    dpi: int = EXPORT_DPI,
    project_name: str | None = None,
) -> list[Path]:
    """
    Salva uma figura nos formatos solicitados.

    Args:
        fig: figura Matplotlib.
        filename: nome do arquivo, sem extensão.
        formats: formatos de saída ('png' e/ou 'svg').
        dpi: resolução da imagem PNG.

    Returns:
        Lista com os caminhos dos arquivos gerados.
    """

    if not filename.strip():
        raise ValueError("O nome do arquivo não pode estar vazio.")

    if Path(filename).name != filename:
        raise ValueError("Informe apenas o nome do arquivo, sem diretórios.")

    if dpi <= 0:
        raise ValueError("O DPI deve ser maior que zero.")

    valid_formats = ("png", "svg")

    if not formats:
        raise ValueError("Informe pelo menos um formato de exportação.")

    if any(fmt not in valid_formats for fmt in formats):
        raise ValueError(
            "Formato inválido. Utilize apenas 'png' ou 'svg'."
        )

        # DEFINE OS DIRETÓRIOS DE SAÍDA

    if project_name is not None:
        if not project_name.strip():
            raise ValueError(
                "O nome do projeto não pode estar vazio."
            )

        if Path(project_name).name != project_name:
            raise ValueError(
                "Informe apenas o nome do projeto, sem diretórios."
            )

        project_output_dir = OUTPUT_DIR / project_name

        png_dir = project_output_dir / "png"
        svg_dir = project_output_dir / "svg"

    else:
        png_dir = PNG_DIR
        svg_dir = SVG_DIR

    # CRIA OS DIRETÓRIOS

    png_dir.mkdir(parents=True, exist_ok=True)
    svg_dir.mkdir(parents=True, exist_ok=True)

    saved_files = []

    # EXPORTA CADA FORMATO
    for fmt in formats:

        output_dir = png_dir if fmt == "png" else svg_dir

        output_path = output_dir / f"{filename}.{fmt}"

        fig.savefig(
            output_path,
            format=fmt,
            dpi=dpi,
            bbox_inches=None,
            facecolor=fig.get_facecolor(),
        )

        saved_files.append(output_path)

    return saved_files
