import pandas as pd

df_excel = pd.read_excel("tiposdedados\Dados Estruturados.xlsx", sheet_name="Planilha Estruturada")
print(df_excel)