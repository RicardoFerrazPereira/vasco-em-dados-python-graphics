
from pathlib import Path
import matplotlib.pyplot as plt

from vedviz.io.loaders import load_csv
from vedviz.io.exporters import save_chart
from vedviz.validation.schemas import validate_g01_matches
from vedviz.metrics.coaches import prepare_coach_performance
from vedviz.charts.comparisons.g01_coach_performance import (
    plot_g01_coach_performance,
)


# 1. Carregar os dados
data_path = Path("data/raw/comparacoes_tecnicos_vasco.csv")
df = load_csv(data_path)

# 2. Validar os dados
df = validate_g01_matches(df)

# 3. Preparar os indicadores
resultado = prepare_coach_performance(df)

# 4. Construir o gráfico
fig, ax = plot_g01_coach_performance(resultado)

# 5. Exportar os arquivos
arquivos = save_chart(
    fig,
    filename="G01_pontos_por_jogo_aproveitamento",
    formats=("png", "svg"),
    project_name="comparacao_treinadores_vasco",
)

print("\nG01 GERADO COM SUCESSO!")

for arquivo in arquivos:
    print(arquivo)

plt.show()
