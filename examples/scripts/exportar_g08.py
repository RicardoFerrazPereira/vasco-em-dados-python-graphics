
from pathlib import Path

import pandas as pd

from vedviz.metrics.coaches import prepare_g08_same_opponents_comparison
from vedviz.charts.comparisons.g08_same_opponents import (
    create_g08_same_opponents_chart,
)

# Carregar os dados
df = pd.read_csv("data/raw/comparacoes_tecnicos_vasco.csv")

# Preparar as métricas
comparison = prepare_g08_same_opponents_comparison(df)

# Criar o gráfico
fig = create_g08_same_opponents_chart(comparison)

# Diretório de saída
output_dir = Path("output/comparacao_treinadores_vasco")
output_dir.mkdir(parents=True, exist_ok=True)

# Exportar PNG em 4K
fig.savefig(
    output_dir / "G08_renato_pedro_mesmos_adversarios.png",
    dpi=300,
    facecolor=fig.get_facecolor(),
    format="png",
)

# Exportar SVG vetorial
fig.savefig(
    output_dir / "G08_renato_pedro_mesmos_adversarios.svg",
    facecolor=fig.get_facecolor(),
    format="svg",
)

print("G08: EXPORTAÇÃO CONCLUÍDA!")
print(f"Arquivos salvos em: {output_dir.resolve()}")
print("PNG: 3840 × 2160 pixels")
print("SVG: formato vetorial")
