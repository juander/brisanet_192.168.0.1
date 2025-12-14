import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# Configuração da Página para ocupar toda a largura e silenciar o menu padrão
st.set_page_config(
    page_title="Radar de Investimento Brisanet",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# URL do GeoJSON dos Estados do Brasil (Fonte pública estável)
GEOJSON_URL = "https://raw.githubusercontent.com/codeforamerica/click_that_hood/master/public/data/brazil-states.geojson"

# --- 1. CARREGAMENTO E TRATAMENTO DE DADOS (ETL) ---
@st.cache_data
def load_data():
    # Carregar dados principais da Anatel
    df_ibc = pd.read_csv('br_anatel_indice_brasileiro_conectividade_municipio.csv')
    
    # Carregar dados de municípios
    df_mun = pd.read_csv('br_bd_diretorios_brasil_municipio.csv')
    
    # Carregar dados de PIB do arquivo CSV
    # Leitura manual para lidar com o formato específico do arquivo
    with open('20251201025428.csv', 'r', encoding='utf-8', errors='ignore') as f:
        linhas = [l.strip() for l in f.readlines()]
    
    # linha[1] -> nomes das UFs, linha[2] -> valores
    ufs = linhas[1].split(';')
    valores = [int(v) for v in linhas[2].split(';')]
    
    df_pib = pd.DataFrame({
        'nome_uf': ufs,
        'pib_2021': valores
    })

    # MERGE 1: IBC + Informações Geográficas
    # IMPORTANTE: Selecionamos apenas colunas necessárias de df_mun e EXCLUÍMOS 'sigla_uf'
    # para evitar conflito com a 'sigla_uf' que já existe no df_ibc.
    cols_mun = ['id_municipio', 'nome', 'nome_uf', 'nome_regiao']
    df_merged = pd.merge(df_ibc, df_mun[cols_mun], on='id_municipio', how='left')
    
    # MERGE 2: Adicionar dados de PIB
    df_final = pd.merge(df_merged, df_pib, on='nome_uf', how='left')
    
    # Limpeza básica: remover linhas sem IBC
    df_final.dropna(subset=['ibc'], inplace=True)
    
    return df_final

df = load_data()

# --- SIDEBAR: FILTROS ---
st.sidebar.header("Filtros Globais")
selected_year = st.sidebar.selectbox("Selecione o Ano", sorted(df['ano'].unique(), reverse=True))
df_filtered = df[df['ano'] == selected_year].copy() # .copy() para evitar warnings de SettingWithCopy

st.sidebar.markdown("---")

st.sidebar.subheader("Coleta de Dados")
st.sidebar.info("""
**Origem:** Anatel e IBGE.

**Período:** 2021 a 2024.

**Metodologia:** Fusão de dados técnicos (densidade de antenas, fibra, 4G/5G) com dados econômicos (PIB Estadual).
""")

st.sidebar.markdown("---")

st.sidebar.caption("**Projeto de Estatística - CIn/UFPE**\n\nFerramenta de análise de conectividade e identificação de oportunidades de investimento.")

# --- ESTRUTURA DO DASHBOARD ---
st.title("Análise Estatística de Conectividade no Brasil")
st.markdown("Dashboard para análise da infraestrutura de telecomunicações e identificação de oportunidades de investimento.")

# Definição das Abas
tabs = st.tabs([ 
    "Caracterização",
    "Mapas de Calor", 
    "Estatística Descritiva", 
    "Correlação e Concorrência", 
    "Análise de Outliers (Z-Score)",
    "Teste de Hipóteses", 
    "Visão Econômica"
])

# --- ABA 1: CARACTERIZAÇÃO ---
with tabs[0]:
    st.header("Caracterização da Base de Dados")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Dicionário de Variáveis (Parte 1)")
        st.markdown("""
        * **ano (Quantitativa Discreta):** Ano de referência (2021-2024).
        * **sigla_uf (Qualitativa Nominal):** Sigla da Unidade Federativa.
        * **id_municipio (Qualitativa Nominal):** Código IBGE do município.
        * **ibc (Quantitativa Contínua):** Índice Brasileiro de Conectividade (0-100). Variável alvo.
        * **cobertura_pop_4g5g (Quantitativa Contínua):** Percentual de moradores com cobertura móvel (4G/5G).
        * **fibra (Qualitativa Nominal):** Indicador de presença de Backhaul de Fibra (0 ou 100).
        * **densidade_smp (Quantitativa Contínua):** Acessos de telefonia móvel por habitante.
        """)
    with col2:
        st.subheader("Dicionário de Variáveis (Parte 2)")
        st.markdown("""
        * **hhi_smp (Quantitativa Contínua):** Índice de competitividade (HHI) da telefonia móvel.
        * **densidade_scm (Quantitativa Contínua):** Acessos de banda larga fixa por habitante.
        * **hhi_scm (Quantitativa Contínua):** Índice de competitividade (HHI) da banda larga fixa.
        * **adensamento_estacoes (Quantitativa Contínua):** Quantidade de estações (ERB) por 10.000 habitantes.
        * **nome_regiao (Qualitativa Nominal):** Região geográfica do município.
        * **pib_2021 (Quantitativa Contínua):** Produto Interno Bruto da UF.
        """)
    st.write("Amostra dos Dados Brutos:")
    st.dataframe(df_filtered.head(), use_container_width=True)

# --- ABA 2: MAPAS DE CALOR ---
with tabs[1]:
    st.header("Geolocalização da Conectividade")
    st.markdown("Visualização espacial do Índice Brasileiro de Conectividade (IBC).")

    col_map1, col_map2 = st.columns(2)

    # MAPA 1: VISÃO REGIONAL
    df_region_mean = df_filtered.groupby('nome_regiao')['ibc'].mean().reset_index()
    # Mapear UF -> Região para plotar no GeoJSON de estados
    df_uf_region_map = df[['sigla_uf', 'nome_regiao']].drop_duplicates()
    df_map_region = pd.merge(df_uf_region_map, df_region_mean, on='nome_regiao', how='left')

    with col_map1:
        st.subheader("Visão por Blocos Regionais")
        fig_map_reg = px.choropleth(
            df_map_region,
            geojson=GEOJSON_URL,
            locations='sigla_uf',
            featureidkey='properties.sigla',
            color='ibc',
            color_continuous_scale="Reds",
            range_color=(df_map_region['ibc'].min(), df_map_region['ibc'].max()),
            hover_name='nome_regiao',
            hover_data={'sigla_uf': True, 'ibc': ':.2f'},
        )
        fig_map_reg.update_geos(fitbounds="locations", visible=False)
        fig_map_reg.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig_map_reg, use_container_width=True)

    # MAPA 2: VISÃO ESTADUAL
    df_uf_mean = df_filtered.groupby(['sigla_uf', 'nome_uf'])['ibc'].mean().reset_index()

    with col_map2:
        st.subheader("Visão Detalhada por UF")
        fig_map_uf = px.choropleth(
            df_uf_mean,
            geojson=GEOJSON_URL,
            locations='sigla_uf',
            featureidkey='properties.sigla',
            color='ibc',
            color_continuous_scale="Blues",
            range_color=(df_uf_mean['ibc'].min(), df_uf_mean['ibc'].max()),
            hover_name='nome_uf',
            hover_data={'ibc': ':.2f'},
        )
        fig_map_uf.update_geos(fitbounds="locations", visible=False)
        fig_map_uf.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig_map_uf, use_container_width=True)

# --- ABA 3: ESTATÍSTICA DESCRITIVA ---
with tabs[2]:
    st.header(f"Análise Descritiva ({selected_year})")
    ibc = df_filtered['ibc']
    
    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Média Nacional", f"{ibc.mean():.2f}")
    c2.metric("Mediana", f"{ibc.median():.2f}")
    c3.metric("Desvio Padrão", f"{ibc.std():.2f}")
    c4.metric("Coef. de Variação", f"{(ibc.std()/ibc.mean()*100):.1f}%")

    st.markdown("---")
    
    # Gráficos
    g1, g2 = st.columns(2)
    with g1:
        st.subheader("Histograma (Distribuição)")
        fig_hist = px.histogram(df_filtered, x="ibc", nbins=40, title="Frequência do IBC", marginal="box")
        st.plotly_chart(fig_hist, use_container_width=True)
    with g2:
        st.subheader("Boxplot (Variabilidade Regional)")
        fig_box = px.box(df_filtered, x="nome_regiao", y="ibc", color="nome_regiao", title="Dispersão por Região")
        st.plotly_chart(fig_box, use_container_width=True)

# --- ABA 4: CORRELAÇÃO ---
with tabs[3]:
    st.header("Análise de Correlação e Concorrência")
    st.markdown("""
    Esta matriz investiga a relação linear entre as variáveis utilizando o coeficiente de Correlação de Pearson.
    * **Objetivo:** Verificar se a concentração de mercado (HHI) impacta negativamente a qualidade (IBC).
    * **Escala:** 1.0 indica correlação positiva perfeita; -1.0 indica correlação negativa perfeita.
    """)

    # Seleção de variáveis numéricas relevantes
    cols_corr = ['ibc', 'pib_2021', 'hhi_scm', 'densidade_scm', 'cobertura_pop_4g5g', 'fibra']
    # Renomeando para ficar bonito no gráfico
    labels_map = {
        'ibc': 'IBC', 'pib_2021': 'PIB (UF)', 'hhi_scm': 'Concentração (HHI)', 
        'densidade_scm': 'Densidade Banda Larga', 'cobertura_pop_4g5g': 'Cobertura 4G/5G', 'fibra': 'Fibra'
    }
    
    df_corr = df_filtered[cols_corr].rename(columns=labels_map).corr()

    fig_heatmap = px.imshow(
        df_corr, 
        text_auto=".2f", 
        color_continuous_scale="RdBu_r", 
        aspect="auto",
        title="Matriz de Correlação"
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)
    
    st.info("**Observação:** Se 'Concentração (HHI)' apresentar correlação negativa com 'IBC', isso indica que mercados mais concentrados tendem a ter infraestrutura de menor qualidade.")

# --- ABA 5: RADAR DE OPORTUNIDADES (Z-SCORE) ---
with tabs[4]:
    st.header("Análise de Outliers (Z-Score)")
    # 'r' adicionado para corrigir SyntaxWarning com escape sequence
    st.markdown(r"""
    O Z-Score é utilizado para normalizar os dados e identificar municípios que desviam significativamente da média nacional.
    * **Fórmula:** $Z = (X - \mu) / \sigma$
    """)
    
    # Cálculo do Z-Score
    df_filtered['z_score_ibc'] = stats.zscore(df_filtered['ibc'])
    
    col_out1, col_out2 = st.columns(2)
    
    with col_out1:
        st.subheader("Municípios com Alta Conectividade")
        st.markdown("Municípios com IBC acima da média ($Z > 2$), servindo como referência de qualidade.")
        top_performers = df_filtered[df_filtered['z_score_ibc'] > 2].sort_values(by='ibc', ascending=False)
        st.dataframe(top_performers[['nome', 'sigla_uf', 'ibc', 'z_score_ibc']].head(20), use_container_width=True)
        
    with col_out2:
        st.subheader("Municípios com Baixa Conectividade")
        st.markdown("Municípios com IBC abaixo da média ($Z < -2$), indicando potencial demanda reprimida.")
        low_performers = df_filtered[df_filtered['z_score_ibc'] < -2].sort_values(by='ibc', ascending=True)
        st.dataframe(low_performers[['nome', 'sigla_uf', 'ibc', 'z_score_ibc']].head(20), use_container_width=True)

# --- ABA 6: TESTE DE HIPÓTESES ---
with tabs[5]:
    st.header("Teste de Hipóteses (Inferência Estatística)")
    st.markdown(r"""
    Este teste verifica se existe diferença estatisticamente significativa na média de conectividade entre duas regiões.
    
    * **$H_0$ (Hipótese Nula):** As médias de IBC das duas regiões são iguais ($\mu_1 = \mu_2$).
    * **$H_1$ (Hipótese Alternativa):** As médias são diferentes ($\mu_1 \neq \mu_2$).
    * **Nível de Confiança:** 95% ($\alpha = 0.05$).
    """)
    
    col_sel1, col_sel2 = st.columns(2)
    regiao_a = col_sel1.selectbox("Região A", df['nome_regiao'].unique(), index=0)
    regiao_b = col_sel2.selectbox("Região B", df['nome_regiao'].unique(), index=1)
    
    if regiao_a == regiao_b:
        st.warning("Selecione regiões diferentes para o teste.")
    else:
        amostra_a = df_filtered[df_filtered['nome_regiao'] == regiao_a]['ibc']
        amostra_b = df_filtered[df_filtered['nome_regiao'] == regiao_b]['ibc']
        
        t_stat, p_val = stats.ttest_ind(amostra_a, amostra_b, equal_var=False)
        
        st.markdown("### Resultados do Teste T")
        col_res1, col_res2, col_res3 = st.columns(3)
        col_res1.metric(f"Média {regiao_a}", f"{amostra_a.mean():.2f}")
        col_res2.metric(f"Média {regiao_b}", f"{amostra_b.mean():.2f}")
        col_res3.metric("Valor-p (P-value)", f"{p_val:.4e}")
        
        if p_val < 0.05:
            st.success(f"**Rejeitamos $H_0$:** Há evidência estatística de diferença significativa entre {regiao_a} e {regiao_b}.")
        else:
            st.error(f"**Não rejeitamos $H_0$:** Não há evidência estatística de diferença significativa entre as médias.")

# --- ABA 7: VISÃO ECONÔMICA ---
with tabs[6]:
    st.header("Análise Econômica (PIB x IBC)")
    
    df_eco = df_filtered.groupby(['nome_uf', 'pib_2021'])['ibc'].mean().reset_index()
    
    # Removido trendline="ols" para evitar erro de falta da biblioteca statsmodels
    fig_scatter = px.scatter(
        df_eco, 
        x="pib_2021", 
        y="ibc", 
        text="nome_uf",
        size="ibc",
        title="Dispersão: PIB Estadual vs Índice de Conectividade",
        labels={'pib_2021': 'PIB Estadual (R$)', 'ibc': 'Média IBC'}
    )
    fig_scatter.update_traces(textposition='top center')
    st.plotly_chart(fig_scatter, use_container_width=True)
    st.caption("**Interpretação:** Estados posicionados no quadrante superior direito apresentam alta riqueza econômica associada a alta conectividade.")