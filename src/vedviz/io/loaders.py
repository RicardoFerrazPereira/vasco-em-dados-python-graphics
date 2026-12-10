
"""
Funções de leitura de dados da biblioteca Vasco em Dados.

Centraliza o carregamento de arquivos utilizados
nas análises e visualizações estatísticas.
"""

from pathlib import Path

import pandas as pd


def load_csv(
    filepath: str | Path,
    separator: str = ",",
    encoding: str = "utf-8",
) -> pd.DataFrame:
    """
    Carrega um arquivo CSV em um DataFrame Pandas.

    Args:
        filepath: caminho do arquivo CSV.
        separator: separador das colunas.
        encoding: codificação do arquivo.

    Returns:
        DataFrame com os dados carregados.

    Raises:
        FileNotFoundError: se o arquivo não existir.
        ValueError: se o caminho não apontar para um CSV.
    """

    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {filepath}"
        )

    if not filepath.is_file():
        raise ValueError(
            f"O caminho informado não é um arquivo: {filepath}"
        )

    if filepath.suffix.lower() != ".csv":
        raise ValueError(
            "O arquivo informado precisa ter extensão .csv."
        )

    if not separator:
        raise ValueError(
            "O separador não pode estar vazio."
        )

    if not encoding:
        raise ValueError(
            "A codificação não pode estar vazia."
        )

    try:
        dataframe = pd.read_csv(
            filepath,
            sep=separator,
            encoding=encoding,
        )

    except UnicodeDecodeError as error:
        raise ValueError(
            f"Não foi possível decodificar o arquivo: {filepath}. "
            "Verifique a codificação."
        ) from error

    except pd.errors.EmptyDataError as error:
        raise ValueError(
            f"O arquivo CSV está vazio: {filepath}"
        ) from error

    if dataframe.empty:
        raise ValueError(
            f"O arquivo CSV não possui registros: {filepath}"
        )

    return dataframe
