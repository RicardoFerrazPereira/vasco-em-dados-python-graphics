
import pandas as pd

df = pd.read_csv(
    "data/raw/comparacoes_tecnicos_vasco.csv"
)

print("\nCOLUNAS DISPONÍVEIS NA BASE:\n")

for coluna in df.columns:
    print(coluna)
