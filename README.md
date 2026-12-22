# brisanet_192.168.0.1

Dashboard estatístico sobre a conectividade dos municípios brasileiros, feito para a disciplina de Estatística do CIn-UFPE.

[English](README.en.md)

## Problema

Encontrar onde a infraestrutura de telecomunicações é fraca a partir de dados públicos, como apoio a decisões de investimento. A variável principal é o Índice Brasileiro de Conectividade (IBC, de 0 a 100).

O nome do repositório é uma referência a redes; o projeto não acessa roteadores nem equipamentos.

## Como rodar

Python 3 e internet (o contorno dos estados é baixado em tempo de execução).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit pandas numpy plotly scipy
streamlit run app.py
```

O painel abre em `http://localhost:8501`.

## O que o painel mostra

- Mapas do IBC por região e por estado
- Estatística descritiva e matriz de correlação de Pearson
- Municípios atípicos por Z-score (acima de 2 ou abaixo de -2)
- Teste t de Welch entre duas regiões, com nível de significância de 5%
- PIB estadual (2021) comparado ao IBC médio

## Dados

| Arquivo | Conteúdo |
|---|---|
| `br_anatel_indice_brasileiro_conectividade_municipio.csv` | IBC por município, 2021 a 2024 (Anatel) |
| `br_bd_diretorios_brasil_municipio.csv`, `br_bd_diretorios_brasil_uf.csv` | Diretórios de municípios e estados |
| `20251201025428.csv` | PIB por estado em 2021 (IBGE) |

## Stack

Python, Streamlit, pandas, NumPy, Plotly, SciPy.

## Autoria

Projeto acadêmico (2025). Código de Juan Henrique Aguiar Paes; documentação original com contribuição de Lucas Marques.
