# spark-vendas

Pipeline de estudo: lê o CSV de vendas da semana, limpa os dados com PySpark e gera um relatório em Excel.

## Requisitos
- Python 3.14
- Java 17 (JDK), instalado em `C:\Program Files\Java\jdk-17`

## Como rodar
    python -m venv venv
    venv\Scripts\Activate
    pip install -r requirements.txt
    python main.py

O relatório sai em `saida/relatorio_vendas_2024-01-08.xlsx`.

## Etapas (pasta `pipeline`)
- `sessao.py`: liga o Spark
- `leitura.py`: lê os CSVs
- `limpeza.py`: converte tipos, remove duplicadas, separa vendas sem valor
- `enriquecimento.py`: junta com o cadastro de lojas
- `agregacao.py`: soma por loja e por região
- `exportacao.py`: gera o Excel
- `config.py`: lê as configurações do `.env`
- `banco.py`: testa a conexão e grava as tabelas no PostgreSQL

## Regras de limpeza
- `cod_loja` é sempre texto (preserva os zeros à esquerda)
- Vendas duplicadas são removidas
- Vendas sem valor vão pra aba **Revisão**
- Vendas de loja fora do cadastro vão pra aba **Revisão**

## Banco de dados
- PostgreSQL rodando, com um banco criado (ex.: `spark_db`)
- Driver JDBC em `jars/postgresql-42.7.10.jar`
- Copiar `.env.example` para `.env` e preencher os dados do banco