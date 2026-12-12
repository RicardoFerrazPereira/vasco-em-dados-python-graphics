
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from vedviz.charts.base import create_figure
from vedviz.style.branding import add_chart_header
from vedviz.style.colors import GRAY, RED, WHITE


def plot_g03_coach_xg(
    dataframe: pd.DataFrame,
    figsize: tuple = (12.8, 7.2),
    theme: str = "dark",
):
    """
    G03 — xG e xGA por jogo.

    Compara a produção e a concessão de oportunidades
    de gol dos treinadores no Campeonato Brasileiro Série A.
    """

    required_columns = [
        "treinador",
        "jogos",
        "xg_por_jogo",
        "xga_por_jogo",
        "diferenca_esperada",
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

    if dataframe.empty:
        raise ValueError("Não existem dados para gerar o gráfico.")

    if dataframe[required_columns].isna().any().any():
        raise ValueError(
            "Existem valores ausentes nas métricas do G03."
        )

    if (dataframe["jogos"] <= 0).any():
        raise ValueError(
            "A quantidade de jogos deve ser maior que zero."
        )

    if (
        (dataframe["xg_por_jogo"] < 0)
        | (dataframe["xga_por_jogo"] < 0)
    ).any():
        raise ValueError(
            "Os valores de xG e xGA não podem ser negativos."
        )

    # Ordem definida para a comparação
    ordem_treinadores = [
        "Fernando Diniz",
        "Renato Gaúcho",
        "Pedro Emanuel",
    ]

    dados = dataframe.copy()

    dados["ordem"] = dados["treinador"].map(
        {nome: indice for indice, nome in enumerate(ordem_treinadores)}
    )

    dados = dados.sort_values("ordem")

    treinadores = dados["treinador"].tolist()
    jogos = dados["jogos"].tolist()
    xg = dados["xg_por_jogo"].to_numpy()
    xga = dados["xga_por_jogo"].to_numpy()
    diferencas = dados["diferenca_esperada"].to_numpy()

    # Criar figura
    fig, ax = create_figure(
        figsize=figsize,
        theme=theme,
    )

    add_chart_header(
        fig,
        title="PRODUÇÃO E CONCESSÃO DE OPORTUNIDADES",
        subtitle="xG e xGA por jogo | Campeonato Brasileiro Série A",
    )

    fig.subplots_adjust(left=0.27)

    
    # Posições e dimensões das barras
    y = np.arange(len(treinadores))
    bar_height = 0.30

    # Barras de xG e xGA
    # xG acima e xGA abaixo
    barras_xg = ax.barh(
        y - bar_height / 2,
        xg,
        height=bar_height,
        color=RED,
        label="xG — esperado a favor",
    )

    barras_xga = ax.barh(
        y + bar_height / 2,
        xga,
        height=bar_height,
        color=WHITE,
        label="xGA — esperado contra",
    )


    # Valores nas barras
    ax.bar_label(
        barras_xg,
        fmt="%.2f",
        padding=5,
        fontsize=10,
    )

    ax.bar_label(
        barras_xga,
        fmt="%.2f",
        padding=5,
        fontsize=10,
    )

    # Identificação dos treinadores e informações secundárias
    rotulos = [
        f"{treinador}\n{jogo} jogos | Diferença: {diferenca:+.2f}"
        for treinador, jogo, diferenca
        in zip(treinadores, jogos, diferencas)
    ]

    ax.set_yticks(y)
    ax.set_yticklabels(rotulos)

    # Configuração dos eixos
    ax.set_xlim(0, 2.0)
    ax.set_xticks(np.arange(0, 2.01, 0.25))
    ax.set_xlabel("Gols esperados por jogo", labelpad=12)

    ax.invert_yaxis()

    # Grade e acabamento
    ax.set_axisbelow(True)
    ax.grid(
        axis="x",
        linestyle="--",
        linewidth=0.7,
        alpha=0.35,
    )

    ax.grid(axis="y", visible=False)

    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)

    ax.tick_params(
        axis="y",
        length=0,
        pad=12,
    )

    # Legenda
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.20),
        frameon=False,
        ncol=2,
    )

    
    fig.subplots_adjust(
        left=0.27,
        right=0.96,
        bottom=0.22,
        top=0.78,
    )

    return fig, ax
