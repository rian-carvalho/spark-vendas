from pyspark.sql import functions as F


def juntar_lojas(df_vendas, df_lojas):
    antes = df_vendas.count()
    df = df_vendas.join(df_lojas, on="cod_loja", how="left")
    print("Join - antes:", antes, "| depois:", df.count())

    com_loja = df.filter(F.col("regiao").isNotNull())
    sem_cadastro = df.filter(F.col("regiao").isNull())
    return com_loja, sem_cadastro