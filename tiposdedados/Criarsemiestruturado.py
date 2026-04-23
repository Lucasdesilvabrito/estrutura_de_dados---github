import pandas as pd

#estrutura de dicionario
dados_json = {
    "Nome": ["Lucas","Andre","Felipe","Henzo","Ligia"],
    "Idade": [18,24,67,34,46],
    "Cidade": ["São Paulo","Mogi das Cruzes","Londres","São Bernardo", "Belo Horizonte"]
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadossemi.json", orient="records", lines=False)