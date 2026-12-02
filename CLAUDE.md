# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Visão geral

Pipeline de estudo em PySpark (modo `local[*]`, Windows): lê o CSV semanal de vendas, limpa, cruza com o cadastro de lojas, agrega, exporta um Excel e grava as tabelas no PostgreSQL via JDBC. Código, nomes e mensagens são em português — mantenha esse padrão.

## Comandos

```powershell
python -m venv venv
venv\Scripts\Activate
pip install -r requirements.txt
python scripts/verificar_ambiente.py   # smoke test: sobe o Spark e mostra um DataFrame (não usa banco)
python main.py                         # roda o pipeline inteiro
```

Não há testes automatizados nem linter configurados.

Pré-requisitos de ambiente:
- Python 3.14, Java 17 em `C:\Program Files\Java\jdk-17` (o caminho está fixo em `pipeline/sessao.py` e `scripts/verificar_ambiente.py`, que setam `JAVA_HOME`).
- PostgreSQL acessível e `.env` preenchido a partir de `.env.example` (`PG_HOST`, `PG_PORT`, `PG_DB`, `PG_USER`, `PG_PASSWORD`). `main.py` chama `testar_conexao` logo no início, então o pipeline falha sem banco.
- Driver JDBC em `jars/postgresql-42.7.10.jar`, adicionado via `spark.driver.extraClassPath` com caminho relativo resolvido a partir do diretório atual — rode sempre a partir da raiz do repositório.
- `requirements.txt` deve ficar em UTF-8. No PowerShell, `pip freeze > requirements.txt` gera UTF-16; use `pip freeze | Out-File -Encoding utf8 requirements.txt`.

## Arquitetura

`main.py` é o orquestrador linear; cada módulo em `pipeline/` expõe funções puras que recebem e devolvem DataFrames:

1. `sessao.criar_sessao` → SparkSession local com o driver JDBC.
2. `leitura` → CSVs com `sep=";"` e `header=True`, **sem inferência de schema** (tudo chega como string; é isso que preserva os zeros à esquerda de `cod_loja`).
3. `limpeza.converter_tipos` → `quantidade` int; `valor_unitario` troca vírgula decimal por ponto e vira `decimal(10,2)`; `data_venda` aceita `yyyy-MM-dd` ou `dd/MM/yyyy` via `coalesce(try_to_date…)`. Depois `remover_duplicadas` e `separar_sem_valor` (valor nulo → revisão).
4. `enriquecimento.juntar_lojas` → left join por `cod_loja`; linhas com `regiao` nula viram "sem cadastro".
5. `agregacao` → `valor_total = quantidade * valor_unitario`; totais por loja e por região (`total_vendido` em `double`).
6. `exportacao.montar_revisao` une as vendas sem valor e as sem cadastro com coluna `motivo` (`unionByName(allowMissingColumns=True)`); `gerar_excel` converte cada DataFrame com `toPandas()` e grava uma aba por item do dict.
7. `banco.gravar_tabela` → `mode="overwrite"` nas tabelas `vendas_por_loja`, `vendas_por_regiao`, `vendas_revisao`. Credenciais vêm de `pipeline/config.py` (`python-dotenv`).

Regras de negócio a preservar:
- `cod_loja` é sempre texto.
- Vendas sem valor e vendas de loja fora do cadastro não entram nos totais; vão para a aba/tabela **Revisão**.

Os caminhos de entrada/saída (`dados/vendas_2024-01-08.csv`, `saida/relatorio_vendas_2024-01-08.xlsx`) estão fixos em `main.py`. `saida/`, `.env` e `venv/` estão no `.gitignore`.

Os dados em `dados/` são sintéticos; `dados/LEIAME_dados.txt` traz uma menção de autoria que não deve ser removida.
