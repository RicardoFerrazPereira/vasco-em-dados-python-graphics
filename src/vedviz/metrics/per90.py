
"""
Cálculo de indicadores por 90 minutos.

Permite comparar o desempenho de jogadores
considerando o tempo efetivamente jogado.
"""


def calculate_per90(
    value: float,
    minutes: float,
) -> float:
    """
    Calcula a frequência de um indicador por 90 minutos.

    Fórmula:
        (valor / minutos) * 90

    Args:
        value: quantidade do indicador.
        minutes: minutos jogados pelo atleta.

    Returns:
        Indicador normalizado por 90 minutos.

    Raises:
        ValueError: se os valores forem negativos.
    """

    if value < 0:
        raise ValueError(
            "O valor do indicador não pode ser negativo."
        )

    if minutes < 0:
        raise ValueError(
            "Os minutos jogados não podem ser negativos."
        )

    if minutes == 0:
        return 0.0

    return (value / minutes) * 90
