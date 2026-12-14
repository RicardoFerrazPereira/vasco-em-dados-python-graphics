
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


G03_COMPETITION = "Campeonato Brasileiro Série A"


G03_MATCH_SCHEMA = pa.DataFrameSchema(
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
        "tournament_name": pa.Column(
            str,
            checks=pa.Check.isin([G03_COMPETITION]),
            nullable=False,
        ),
        "status": pa.Column(
            str,
            checks=pa.Check.isin(["finished"]),
            nullable=False,
        ),
        "vasco_expected_goals": pa.Column(
            float,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
        "opponent_expected_goals": pa.Column(
            float,
            checks=pa.Check.ge(0),
            nullable=False,
        ),
    },
    strict=False,
    coerce=True,
)


def validate_g03_matches(dataframe):
    """
    Valida os dados utilizados no G03.

    Considera exclusivamente partidas finalizadas do
    Campeonato Brasileiro Série A.

    Verifica:
    - Identificação única das partidas;
    - Presença do treinador;
    - Competição correta;
    - Partidas finalizadas;
    - Valores válidos de xG e xGA.
    """

    required_columns = [
        "match_id",
        "vasco_manager",
        "tournament_name",
        "status",
        "vasco_expected_goals",
        "opponent_expected_goals",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    brazilian_matches = dataframe[
        (dataframe["tournament_name"] == G03_COMPETITION)
        & (dataframe["status"] == "finished")
    ].copy()

    if brazilian_matches.empty:
        raise ValueError(
            "Não existem partidas finalizadas do Brasileirão."
        )

    return G03_MATCH_SCHEMA.validate(brazilian_matches)



G04_MATCH_SCHEMA = pa.DataFrameSchema(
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
            checks=pa.Check.isin(["finished"]),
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


def validate_g04_matches(dataframe):
    """
    Valida os dados utilizados no G04.

    Verifica:
    - Identificação única das partidas;
    - Presença do treinador;
    - Partidas finalizadas;
    - Gols sofridos válidos.
    """

    required_columns = [
        "match_id",
        "vasco_manager",
        "status",
        "opponent_score",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    finished_matches = dataframe[
        dataframe["status"] == "finished"
    ].copy()

    if finished_matches.empty:
        raise ValueError(
            "Não existem partidas finalizadas para análise."
        )

    return G04_MATCH_SCHEMA.validate(finished_matches)



G05B_COMPETITION = "Campeonato Brasileiro Série A"

G05B_MANAGERS = [
    "Fernando Diniz",
    "Renato Gaúcho",
    "Pedro Emanuel",
]

G05B_MATCH_SCHEMA = pa.DataFrameSchema(
    {
        "match_id": pa.Column(int, nullable=False, unique=True),
        "match_date": pa.Column(object, nullable=False),
        "vasco_manager": pa.Column(
            str,
            checks=pa.Check.isin(G05B_MANAGERS),
            nullable=False,
        ),
        "tournament_name": pa.Column(
            str,
            checks=pa.Check.isin([G05B_COMPETITION]),
            nullable=False,
        ),
        "status": pa.Column(
            str,
            checks=pa.Check.isin(["finished"]),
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


def validate_g05b_matches(dataframe):
    import pandas as pd

    required_columns = [
        "match_id",
        "match_date",
        "vasco_manager",
        "tournament_name",
        "status",
        "result_normal_time",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    brazilian_matches = dataframe[
        (dataframe["tournament_name"] == G05B_COMPETITION)
        & (dataframe["status"] == "finished")
    ].copy()

    if brazilian_matches.empty:
        raise ValueError(
            "Nenhuma partida finalizada do Campeonato Brasileiro foi encontrada."
        )

    brazilian_matches["match_date"] = pd.to_datetime(
        brazilian_matches["match_date"],
        errors="raise",
    )

    brazilian_matches = G05B_MATCH_SCHEMA.validate(
        brazilian_matches
    )

    return brazilian_matches
