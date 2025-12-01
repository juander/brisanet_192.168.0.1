import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# Configuração da Página para ocupar toda a largura e silenciar o menu padrão
st.set_page_config(
    page_title="Investment Radar - Análise Estatística IBC",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 1. CARREGAMENTO E TRATAMENTO DE DADOS ---
@st.cache_data
def load_data():
    # Carregar dados principais da Anatel
    df_ibc = pd.read_csv('br_anatel_indice_brasileiro_conectividade_municipio.csv.gz', compression='gzip')
    
    # Carregar dados de municípios (para obter nomes e regiões)
    df_mun = pd.read_csv('br_bd_diretorios_brasil_municipio.csv.gz', compression='gzip')
    
    # Dados de PIB (Manual - conforme fornecido)
    data_pib = {
        'nome_uf': [
            'Acre', 'Alagoas', 'Amapá', 'Amazonas', 'Bahia', 'Ceará', 'Distrito Federal', 
            'Espírito Santo', 'Goiás', 'Maranhão', 'Mato Grosso', 'Mato Grosso do Sul', 
            'Minas Gerais', 'Paraná', 'Paraíba', 'Pará', 'Pernambuco', 'Piauí', 
            'Rio Grande do Norte', 'Rio Grande do Sul', 'Rio de Janeiro', 'Rondônia', 
            'Roraima', 'Santa Catarina', 'Sergipe', 'São Paulo', 'Tocantins'
        ],
        'pib_2021': [
            21374440, 76265620, 20099851, 131531038, 352617852, 194884802, 286943782,
            186336505, 269627874, 124980720, 233390203, 142203766, 857593214, 549973062,
            77470331, 262904979, 220813522, 64028303, 80180733, 581283677, 949300770,
            58170096, 18202579, 428570889, 51861397, 2719751231, 51780764
        ]
    }
    df_pib = pd.DataFrame(data_pib)

    # MERGE 1: IBC + Informações Geográficas (Municipios)
    df_merged = pd.merge(
        df_ibc, 
        df_mun[['id_municipio', 'nome', 'nome_uf', 'nome_regiao', 'sigla_uf']], 
        on='id_municipio', 
        how='left'
    )
    
    # MERGE 2: Adicionar dados de PIB
    df_final = pd.merge(df_merged, df_pib, on='nome_uf', how='left')
    
    # Limpeza básica
    df_final.dropna(subset=['ibc'], inplace=True)
    
    return df_final

df = load_data()

# --- SIDEBAR: FILTROS ---
st.sidebar.header("Filtros Globais")
selected_year = st.sidebar.selectbox("Selecione o Ano", sorted(df['ano'].unique(), reverse=True))
df_filtered = df[df['ano'] == selected_year]

st.sidebar.markdown("---")
st.sidebar.info("Projeto de Estatística - CIn/UFPE")

# --- ESTRUTURA DO DASHBOARD ---
st.title("📡 Investment Radar: Análise Estatística de Conectividade")
st.markdown("Este dashboard aplica conceitos estatísticos para analisar a infraestrutura de telecomunicações no Brasil, identificando oportunidades de investimento.")

tabs = st.tabs(["📋 Caracterização", "📊 Estatística Descritiva", "🧪 Teste de Hipóteses", "🎲 Probabilidade", "📈 Visão Econômica"])

# --- ABA 1: CARACTERIZAÇÃO DOS DADOS ---
with tabs[0]:
    st.header("Caracterização da Base de Dados")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📌 Coleta de Dados")
        st.info("""
        **Origem:** Agência Nacional de Telecomunicações (Anatel) e IBGE.
        
        **Método de Coleta:** Os dados do Índice Brasileiro de Conectividade (IBC) são compilados pela Anatel através da coleta de dados operacionais das prestadoras de telecomunicações. Os dados econômicos (PIB) são provenientes das Contas Regionais do IBGE.
        """)
        
    with col2:
        st.subheader("🗂 Dicionário de Variáveis")
        st.markdown("""
        * **IBC (Quantitativa Contínua):** Índice Brasileiro de Conectividade (0 a 100).
        * **Densidade SMP (Quantitativa Contínua):** Acessos móveis por habitantes.
        * **Fibra (Qualitativa Nominal):** Presença de Backhaul de Fibra.
        * **PIB (Quantitativa Contínua):** Produto Interno Bruto da UF.
        * **Região (Qualitativa Nominal):** Região geográfica do município.
        """)

    st.subheader("Amostra dos Dados")
    st.dataframe(df_filtered.head(), use_container_width=True)

# --- ABA 2: ESTATÍSTICA DESCRITIVA ---
with tabs[1]:
    st.header(f"Análise Descritiva do IBC ({selected_year})")
    
    # Medidas de Posição e Dispersão
    col1, col2, col3, col4 = st.columns(4)
    ibc_series = df_filtered['ibc']
    
    col1.metric("Média (M)", f"{ibc_series.mean():.2f}")
    col2.metric("Mediana (Md)", f"{ibc_series.median():.2f}")
    col3.metric("Desvio Padrão (σ)", f"{ibc_series.std():.2f}")
    col4.metric("Coef. Variação", f"{(ibc_series.std() / ibc_series.mean() * 100):.1f}%")

    st.markdown("---")
    
    # Visualização: Distribuição de Frequências (Histograma)
    col_graph1, col_graph2 = st.columns(2)
    
    with col_graph1:
        st.subheader("Distribuição de Frequências (Histograma)")
        fig_hist = px.histogram(
            df_filtered, 
            x="ibc", 
            nbins=30, 
            title="Histograma do IBC (Nacional)",
            color_discrete_sequence=['#3366CC'],
            marginal="box"
        )
        fig_hist.update_layout(xaxis_title="Índice de Conectividade", yaxis_title="Frequência")
        # Correção do warning: trocando use_container_width por theme="streamlit" implicito
        st.plotly_chart(fig_hist, use_container_width=True)
        st.caption("**Interpretação:** O formato do histograma indica a simetria da distribuição dos dados.")

    with col_graph2:
        st.subheader("Variabilidade por Região (Boxplot)")
        fig_box = px.box(
            df_filtered, 
            x="nome_regiao", 
            y="ibc", 
            color="nome_regiao",
            title="Boxplot de IBC por Região"
        )
        st.plotly_chart(fig_box, use_container_width=True)
        st.caption("**Interpretação:** O Boxplot mostra a mediana, quartis e outliers.")

# --- ABA 3: TESTE DE HIPÓTESES ---
with tabs[2]:
    st.header("Teste de Hipóteses (Inferência Estatística)")
    # CORREÇÃO AQUI: Uso de r""" para Raw String (corrige o warning do \mu)
    st.markdown(r"""
    Vamos verificar se existe diferença estatisticamente significativa na média de conectividade entre duas regiões.
    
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
            st.success(f"**Rejeitamos $H_0$**: Há evidência estatística de diferença entre {regiao_a} e {regiao_b}.")
        else:
            st.error(f"**Falhamos em rejeitar $H_0$**: Médias estatisticamente iguais.")

# --- ABA 4: PROBABILIDADE ---
with tabs[3]:
    st.header("Cálculo de Probabilidade")
    st.markdown("Estimativa da probabilidade de encontrar um município com **Alta Conectividade** dado que ele pertence a uma região específica.")
    
    limite_ibc = st.slider("Definir limite para 'Alta Conectividade'", 0, 100, 70)
    
    probs = []
    regioes = df_filtered['nome_regiao'].unique()
    
    for reg in regioes:
        total_mun = len(df_filtered[df_filtered['nome_regiao'] == reg])
        mun_alta = len(df_filtered[(df_filtered['nome_regiao'] == reg) & (df_filtered['ibc'] > limite_ibc)])
        prob = (mun_alta / total_mun) * 100 if total_mun > 0 else 0
        probs.append({'Região': reg, 'Probabilidade (%)': prob})
    
    df_prob = pd.DataFrame(probs).sort_values(by='Probabilidade (%)', ascending=False)
    
    fig_bar = px.bar(df_prob, x='Região', y='Probabilidade (%)', title=f"Probabilidade de IBC > {limite_ibc}", text_auto='.1f')
    st.plotly_chart(fig_bar, use_container_width=True)

# --- ABA 5: VISÃO ECONÔMICA ---
with tabs[4]:
    st.header("Relação PIB vs Conectividade")
    
    df_eco = df_filtered.groupby(['nome_uf', 'pib_2021'])['ibc'].mean().reset_index()
    
    fig_scatter = px.scatter(
        df_eco, 
        x="pib_2021", 
        y="ibc", 
        text="nome_uf",
        size="ibc",
        title=f"Dispersão: PIB da UF vs Média IBC",
        labels={"pib_2021": "PIB da UF (R$)", "ibc": "Média do IBC"}
    )
    fig_scatter.update_traces(textposition='top center')
    st.plotly_chart(fig_scatter, use_container_width=True)