import os
from pyspark.sql import SparkSession
from pathlib import Path


def criar_sessao(nome="vendas"):
    os.environ["JAVA_HOME"] = r"C:\Program Files\Java\jdk-17"

    return (
        SparkSession.builder.appName(nome)
        .master("local[*]")
        .config("spark.driver.extraClassPath", str(Path("jars/postgresql-42.7.10.jar").resolve()))
        .getOrCreate()
    )