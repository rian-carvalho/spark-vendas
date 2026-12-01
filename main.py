from pipeline.sessao import criar_sessao
from pipeline.leitura import ler_vendas, ler_lojas
from pipeline.limpeza import converter_tipos, remover_duplicadas, separar_sem_valor
from pipeline.enriquecimento import juntar_lojas
from pipeline.agregacao import calcular_valor_total, total_por_loja, total_por_regiao
from pipeline.exportacao import montar_revisao, gerar_excel
from pipeline.banco import testar_conexao
from pipeline.banco import testar_conexao, gravar_tabela

spark = criar_sessao()
testar_conexao(spark)

df_vendas = ler_vendas(spark, "dados/vendas_2024-01-08.csv")
df_lojas = ler_lojas(spark, "dados/lojas.csv")

df_vendas = converter_tipos(df_vendas)
df_vendas = remover_duplicadas(df_vendas)
df_validas, df_revisao = separar_sem_valor(df_vendas)
df_validas, sem_cadastro = juntar_lojas(df_validas, df_lojas)

print("Válidas:", df_validas.count())
print("Revisão:", df_revisao.count())
print("Sem cadastro:", sem_cadastro.count())

df_validas = calcular_valor_total(df_validas)
por_loja = total_por_loja(df_validas)
por_regiao = total_por_regiao(df_validas)

revisao = montar_revisao(df_revisao, sem_cadastro)

gerar_excel(
    "saida/relatorio_vendas_2024-01-08.xlsx",
    {"Por loja": por_loja, "Por região": por_regiao, "Revisão": revisao},
)

gravar_tabela(por_loja, "vendas_por_loja")
gravar_tabela(por_regiao, "vendas_por_regiao")
gravar_tabela(revisao, "vendas_revisao")

spark.stop()