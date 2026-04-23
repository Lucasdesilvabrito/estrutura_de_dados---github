#dados estruturados
#criacao de arquivos estruturados


# pip install pandas
# pip install openpyxl

import pandas as pd

#estrutura de dicionario
dados_planilha = {
    "Nome": ["Lucas","Andre","Felipe","Henzo","Ligia"],
    "Idade": [18,24,67,34,46],
    "Cidade": ["São Paulo","Mogi das Cruzes","Londres","São Bernardo", "Belo Horizonte"]
}

df_planilha = pd.DataFrame(dados_planilha)


print(df_planilha)

with pd.ExcelWriter("Dados Estruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=False)

