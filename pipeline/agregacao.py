from pyspark.sql import functions as F


def calcular_valor_total(df):
    return df.withColumn("valor_total", F.col("quantidade") * F.col("valor_unitario"))


def total_por_loja(df):
    return (
        df.groupBy("cod_loja", "nome_loja", "regiao")
        .agg(F.sum("valor_total").cast("double").alias("total_vendido"))
        .orderBy(F.desc("total_vendido"))
    )


def total_por_regiao(df):
    return (
        df.groupBy("regiao")
        .agg(F.sum("valor_total").cast("double").alias("total_vendido"))
        .orderBy(F.desc("total_vendido"))
    )