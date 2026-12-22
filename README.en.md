# brisanet_192.168.0.1

Statistical dashboard on the connectivity of Brazilian municipalities, built for the Statistics course at CIn-UFPE.

[Português](README.md)

## Problem

Find where telecommunications infrastructure is weak using public data, to support investment decisions. The main variable is the Brazilian Connectivity Index (IBC, 0 to 100).

The repository name is a networking reference; the project does not access routers or any equipment.

## Running

Python 3 and internet access (state outlines are downloaded at runtime).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit pandas numpy plotly scipy
streamlit run app.py
```

The dashboard opens at `http://localhost:8501`. The interface is in Portuguese.

## What the dashboard shows

- IBC maps by region and by state
- Descriptive statistics and Pearson correlation matrix
- Outlier municipalities by Z-score (above 2 or below -2)
- Welch's t-test between two regions, at a 5% significance level
- State GDP (2021) compared with the average IBC

## Data

| File | Content |
|---|---|
| `br_anatel_indice_brasileiro_conectividade_municipio.csv` | IBC per municipality, 2021 to 2024 (Anatel) |
| `br_bd_diretorios_brasil_municipio.csv`, `br_bd_diretorios_brasil_uf.csv` | Municipality and state directories |
| `20251201025428.csv` | GDP per state in 2021 (IBGE) |

## Stack

Python, Streamlit, pandas, NumPy, Plotly, SciPy.

## Authorship

Academic project (2025). Code by Juan Henrique Aguiar Paes; original documentation with a contribution from Lucas Marques.
