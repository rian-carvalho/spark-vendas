def ler_vendas(spark, caminho):
    return spark.read.csv(caminho, header=True, sep=";")


def ler_lojas(spark, caminho):
    return spark.read.csv(caminho, header=True, sep=";")