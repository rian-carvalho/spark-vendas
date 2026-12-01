from pathlib import Path

import pandas as pd
from pyspark.sql import functions as F


def montar_revisao(df_revisao, sem_cadastro):
    return df_revisao.withColumn("motivo", F.lit("valor vazio")).unionByName(
        sem_cadastro.withColumn("motivo", F.lit("loja sem cadastro")),
        allowMissingColumns=True,
    )


def gerar_excel(caminho, abas):
    Path(caminho).parent.mkdir(exist_ok=True)
    with pd.ExcelWriter(caminho) as excel:
        for nome, df in abas.items():
            df.toPandas().to_excel(excel, sheet_name=nome, index=False)
    print("Excel gerado:", caminho)