from pipeline.config import PG_URL, PG_PROPS


def testar_conexao(spark):
    df = spark.read.jdbc(PG_URL, "(SELECT version()) AS teste", properties=PG_PROPS)
    df.show(truncate=False)

def gravar_tabela(df, nome_tabela):
    df.write.jdbc(PG_URL, nome_tabela, mode="overwrite", properties=PG_PROPS)
    print("Tabela gravada:", nome_tabela)