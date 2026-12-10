
"""
Cálculo de percentis para indicadores de desempenho.

Permite comparar jogadores em relação
a uma população de referência.
"""

import numpy as np


def calculate_percentiles(
    values,
    method: str = "average",
) -> np.ndarray:
    """
    Calcula o percentil de cada valor em uma distribuição.

    Args:
        values: lista, série ou array de valores.
        method: método de cálculo dos percentis.

    Returns:
        Array com os percentis correspondentes.

    Observação:
        Os valores são classificados em relação
        à própria distribuição informada.
    """

    valid_methods = ("average", "min", "max")

    if method not in valid_methods:
        raise ValueError(
            f"Método inválido: {method}. "
            f"Utilize um destes: {valid_methods}."
        )

    values = np.asarray(values, dtype=float)

    if values.ndim != 1:
        raise ValueError("Os valores devem formar uma lista unidimensional.")

    if len(values) == 0:
        raise ValueError("A distribuição não pode estar vazia.")

    if not np.isfinite(values).all():
        raise ValueError("A distribuição contém valores inválidos.")

    from scipy.stats import rankdata

    ranks = rankdata(values, method=method)

    percentiles = (
        (ranks - 1) / (len(values) - 1) * 100
        if len(values) > 1
        else np.array([50.0])
    )

    return percentiles
