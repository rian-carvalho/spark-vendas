from pyspark.sql import functions as F


def converter_tipos(df):
    df = df.withColumn("quantidade", F.col("quantidade").cast("int"))
    df = df.withColumn(
        "valor_unitario",
        F.regexp_replace("valor_unitario", ",", ".").cast("decimal(10,2)"),
    )
    df = df.withColumn(
        "data_venda",
        F.coalesce(
            F.try_to_date("data_venda", "yyyy-MM-dd"),
            F.try_to_date("data_venda", "dd/MM/yyyy"),
        ),
    )
    return df


def remover_duplicadas(df):
    antes = df.count()
    df = df.dropDuplicates()
    print("Duplicadas removidas:", antes - df.count())
    return df


def separar_sem_valor(df):
    validas = df.filter(F.col("valor_unitario").isNotNull())
    revisao = df.filter(F.col("valor_unitario").isNull())
    return validas, revisao