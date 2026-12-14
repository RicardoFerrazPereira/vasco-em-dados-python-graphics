
import matplotlib.pyplot as plt

from vedviz.style.branding import add_figure_logo

from vedviz.charts.base import create_figure, style_axes
from vedviz.style.colors import (
    LIGHT_GRAY,
    GRAY,
    RED,
    WHITE,
)


def plot_g05b_coach_brazilian_ppg(dataframe):
    fig, ax = create_figure(figsize=(12.8, 7.2))

    periods = ["P1", "P2", "P3"]

    manager_styles = {
        "Fernando Diniz": {
            "color": LIGHT_GRAY,
            "label": "Fernando Diniz",
            "value_offsets": {
                "P1": (0, 8),
                "P2": (0, 8),
                "P3": (0, -18),
            },
            "games_offsets": {
                "P1": (0, 21),
                "P2": (0, 21),
                "P3": (0, -28),
            },
        },
        "Renato Gaúcho": {
            "color": GRAY,
            "label": "Renato Gaúcho",
            "value_offsets": {
                "P1": (0, -18),
                "P2": (0, -18),
                "P3": (0, 10),
            },
            "games_offsets": {
                "P1": (0, -27),
                "P2": (0, -28),
                "P3": (0, 24),
            },
        },
        "Pedro Emanuel": {
            "color": RED,
            "label": "Pedro Emanuel",
            "value_offsets": {
                "P1": (0, 12),
                "P2": (0, 10),
                "P3": (0, 10),
            },
            "games_offsets": {
                "P1": (0, 25),
                "P2": (0, 24),
                "P3": (0, 24),
            },
        },
    }

    for manager, style in manager_styles.items():
        manager_data = (
            dataframe[dataframe["manager"] == manager]
            .set_index("period")
            .reindex(periods)
        )

        values = manager_data["ppg"].tolist()
        games = manager_data["games"].tolist()

        ax.plot(
            periods,
            values,
            color=style["color"],
            linewidth=2.8,
            marker="o",
            markersize=9,
            label=style["label"],
            zorder=3,
        )

        for x, y, game_count in zip(periods, values, games):
            ax.annotate(
                f"{y:.2f}",
                (x, y),
                xytext=style["value_offsets"][x],
                textcoords="offset points",
                ha="center",
                color=style["color"],
                fontsize=12,
                fontweight="bold",
            )

            ax.annotate(
                f"{game_count} jogos",
                (x, y),
                xytext=style["games_offsets"][x],
                textcoords="offset points",
                ha="center",
                color=WHITE,
                fontsize=8,
                alpha=0.75,
            )

    ax.set_ylim(0, 3)
    ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5, 3])

    ax.set_xlabel("EVOLUÇÃO POR PERÍODO", labelpad=12)
    ax.set_ylabel("PONTOS POR JOGO (PPG)", labelpad=12)

    ax.set_title(
        "EVOLUÇÃO DO DESEMPENHO NO CAMPEONATO BRASILEIRO",
        pad=22,
    )

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.13),
        ncol=3,
        frameon=False,
    )

    style_axes(ax)

    fig.subplots_adjust(
        left=0.09,
        right=0.96,
        top=0.84,
        bottom=0.22,
    )

    add_figure_logo(fig)

    return fig, ax
