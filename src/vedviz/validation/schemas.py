
"""
Schemas de validação de dados do Vasco em Dados.

Centraliza estruturas e regras de validação
para os DataFrames utilizados nas análises.
"""

import pandera.pandas as pa


# SCHEMA GENÉRICO DE PARTIDAS

MATCH_SCHEMA = pa.DataFrameSchema(
    {
        "partida_id": pa.Column(
            int,
            nullable=False,
        ),
        "data": pa.Column(
            str,
            nullable=False,
        ),
        "adversario": pa.Column(
            str,
            nullable=False,
        ),
        "gols_vasco": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
        "gols_adversario": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
    },
    strict=False,
    coerce=True,
)


# FUNÇÃO DE VALIDAÇÃO

def validate_dataframe(
    dataframe,
    schema: pa.DataFrameSchema,
):
    """
    Valida um DataFrame utilizando o schema informado.

    Args:
        dataframe: DataFrame Pandas.
        schema: estrutura de validação Pandera.

    Returns:
        DataFrame validado.
    """

    return schema.validate(dataframe)



# ==========================================
# VALIDAÇÃO DOS DADOS DO GRÁFICO G01
# ==========================================

G01_MATCH_SCHEMA = pa.DataFrameSchema(
    {
        "match_id": pa.Column(
            int,
            nullable=False,
            unique=True,
        ),
        "vasco_manager": pa.Column(
            str,
            nullable=False,
        ),
        "status": pa.Column(
            str,
            nullable=False,
        ),
        "result_normal_time": pa.Column(
            str,
            checks=pa.Check.isin(["WIN", "DRAW", "LOSS"]),
            nullable=False,
        ),
    },
    strict=False,
    coerce=True,
)


def validate_g01_matches(dataframe):
    """
    Valida os dados de partidas utilizados no G01.

    Verifica:
    - Identificação única das partidas;
    - Presença do treinador;
    - Presença do status da partida;
    - Validade do resultado no tempo normal.
    """

    return G01_MATCH_SCHEMA.validate(dataframe)



# ==========================================
# VALIDAÇÃO DOS DADOS DO GRÁFICO G02
# ==========================================

G02_MATCH_SCHEMA = pa.DataFrameSchema(
    {
        "match_id": pa.Column(
            int,
            nullable=False,
            unique=True,
        ),
        "vasco_manager": pa.Column(
            str,
            nullable=False,
        ),
        "status": pa.Column(
            str,
            nullable=False,
        ),
        "vasco_score": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
        "opponent_score": pa.Column(
            int,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
    },
    strict=False,
    coerce=True,
)


def validate_g02_matches(dataframe):
    """
    Valida os dados de placar utilizados no G02.

    Verifica:
    - Identificação única das partidas;
    - Presença do treinador;
    - Presença do status;
    - Gols marcados e sofridos válidos.
    """

    return G02_MATCH_SCHEMA.validate(dataframe)

