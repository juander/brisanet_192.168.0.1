# Radar de Investimento Brisanet

## Dashboard de Análise Estatística de Conectividade no Brasil

Projeto acadêmico desenvolvido para a disciplina de Estatística do Centro de Informática (CIn) da Universidade Federal de Pernambuco (UFPE). A ferramenta realiza análise da infraestrutura de telecomunicações brasileira e identificação de oportunidades de investimento através de técnicas estatísticas.

---

## Sumário

1. [Descrição do Projeto](#descrição-do-projeto)
2. [Funcionalidades](#funcionalidades)
3. [Tecnologias Utilizadas](#tecnologias-utilizadas)
4. [Estrutura do Projeto](#estrutura-do-projeto)
5. [Descrição dos Dados](#descrição-dos-dados)
6. [Requisitos do Sistema](#requisitos-do-sistema)
7. [Instalação](#instalação)
8. [Execução](#execução)
9. [Guia de Uso](#guia-de-uso)
10. [Metodologia Estatística](#metodologia-estatística)
11. [Referências](#referências)

---

## Descrição do Projeto

O Radar de Investimento Brisanet é uma aplicação web analítica que integra dados públicos da ANATEL (Agência Nacional de Telecomunicações) e do IBGE (Instituto Brasileiro de Geografia e Estatística) com os seguintes objetivos:

- Mapear a infraestrutura de conectividade dos municípios brasileiros
- Identificar regiões com demanda reprimida por serviços de telecomunicações
- Analisar a relação entre desenvolvimento econômico e conectividade
- Detectar oportunidades de investimento através de análise estatística

A variável principal utilizada é o Índice Brasileiro de Conectividade (IBC), um indicador que varia de 0 a 100 e mensura a qualidade da infraestrutura de telecomunicações de cada município brasileiro.

---

## Funcionalidades

O dashboard é organizado em sete módulos:

### 1. Caracterização da Base de Dados
- Dicionário completo de variáveis
- Classificação tipológica (quantitativas e qualitativas)
- Visualização de amostra dos dados brutos

### 2. Mapas de Calor
- Visualização geoespacial do IBC por região geográfica
- Mapa coroplético por Unidade Federativa
- Elementos interativos para consulta de valores

### 3. Estatística Descritiva
- Métricas de tendência central: média e mediana
- Métricas de dispersão: desvio padrão e coeficiente de variação
- Histograma da distribuição do IBC
- Boxplot de variabilidade por região

### 4. Correlação e Concorrência
- Matriz de correlação de Pearson
- Análise do impacto da concentração de mercado (Índice HHI)
- Investigação de relações entre variáveis econômicas e de conectividade

### 5. Análise de Outliers (Z-Score)
- Identificação de municípios com alta conectividade (Z > 2)
- Identificação de municípios com baixa conectividade (Z < -2)
- Ranking de potenciais oportunidades de investimento

### 6. Teste de Hipóteses
- Teste T de Student para comparação de médias regionais
- Configuração com nível de confiança de 95%
- Geração automática de conclusões estatísticas

### 7. Visão Econômica
- Gráfico de dispersão PIB versus IBC
- Análise da relação entre riqueza estadual e conectividade
- Identificação de quadrantes de oportunidade

---

## Tecnologias Utilizadas

| Componente | Versão Mínima | Função |
|------------|---------------|--------|
| Python | 3.8 | Linguagem de programação |
| Streamlit | 1.28 | Framework de interface web |
| Pandas | 2.0 | Manipulação e análise de dados |
| NumPy | 1.24 | Computação numérica |
| Plotly | 5.18 | Visualizações interativas |
| SciPy | 1.11 | Funções estatísticas |

---

## Estrutura do Projeto

```
brisanet_192.168.0.1-main/
|
|-- app.py
|       Aplicacao principal Streamlit
|
|-- br_anatel_indice_brasileiro_conectividade_municipio.csv
|       Dados do IBC por municipio (2021-2024)
|
|-- br_bd_diretorios_brasil_municipio.csv
|       Diretorio de municipios brasileiros (IBGE)
|
|-- br_bd_diretorios_brasil_uf.csv
|       Diretorio de Unidades Federativas
|
|-- 20251201025428.csv
|       Dados de PIB por UF (IBGE, 2021)
|
|-- .gitignore
|       Configuracao de arquivos ignorados pelo Git
|
|-- README.md
        Documentacao do projeto
```

---

## Descrição dos Dados

### Índice Brasileiro de Conectividade (IBC) - ANATEL

Arquivo: `br_anatel_indice_brasileiro_conectividade_municipio.csv`

| Variável | Tipo | Descrição |
|----------|------|-----------|
| ano | Quantitativa Discreta | Ano de referência (2021-2024) |
| sigla_uf | Qualitativa Nominal | Sigla da Unidade Federativa |
| id_municipio | Qualitativa Nominal | Código IBGE do município (7 dígitos) |
| ibc | Quantitativa Contínua | Índice Brasileiro de Conectividade (0-100) |
| cobertura_pop_4g5g | Quantitativa Contínua | Percentual de moradores com cobertura móvel 4G/5G |
| fibra | Qualitativa Nominal | Presença de Backhaul de Fibra (0 ou 100) |
| densidade_smp | Quantitativa Contínua | Acessos de telefonia móvel por habitante |
| hhi_smp | Quantitativa Contínua | Índice HHI de concentração de mercado (telefonia móvel) |
| densidade_scm | Quantitativa Contínua | Acessos de banda larga fixa por habitante |
| hhi_scm | Quantitativa Contínua | Índice HHI de concentração de mercado (banda larga) |
| adensamento_estacoes | Quantitativa Contínua | Estações Rádio Base (ERB) por 10.000 habitantes |

### Dados Geográficos - IBGE

Arquivo: `br_bd_diretorios_brasil_municipio.csv`

Contém informações complementares dos municípios:
- Identificadores (código IBGE, código TSE, código Receita Federal)
- Nome do município
- Região geográfica, mesorregião e microrregião
- Região metropolitana (quando aplicável)
- DDD
- Coordenadas geográficas (centroide)

### Dados de Unidades Federativas

Arquivo: `br_bd_diretorios_brasil_uf.csv`

Contém o mapeamento entre código, sigla, nome e região de cada UF.

### Dados Econômicos - IBGE

Arquivo: `20251201025428.csv`

Contém o Produto Interno Bruto (PIB) estadual referente ao ano de 2021.

---

## Requisitos do Sistema

### Hardware
- Processador: 2 GHz ou superior
- Memória RAM: 4 GB (mínimo), 8 GB (recomendado)
- Espaço em disco: 500 MB

### Software
- Sistema Operacional: Windows 10/11, Linux (Ubuntu 18.04+), macOS 10.14+
- Python 3.8 ou superior
- Navegador web moderno (Chrome, Firefox, Edge, Safari)
- Conexão com a internet (necessária para carregar mapas geográficos)

---

## Instalação

### Passo 1: Obter o código-fonte

Opção A - Via Git:
```bash
git clone https://github.com/seu-usuario/brisanet_192.168.0.1.git
cd brisanet_192.168.0.1-main
```

Opção B - Via arquivo ZIP:
```bash
unzip brisanet_192.168.0.1-main.zip
cd brisanet_192.168.0.1-main
```

### Passo 2: Criar ambiente virtual (recomendado)

No Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

No Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Passo 3: Instalar dependências

Opção A - Instalação direta:
```bash
pip install streamlit pandas numpy plotly scipy
```

Opção B - Via arquivo de requisitos:

Criar arquivo `requirements.txt` com o seguinte conteúdo:
```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.18.0
scipy>=1.11.0
```

Executar instalação:
```bash
pip install -r requirements.txt
```

---

## Execução

### Iniciar a aplicação

Com o ambiente virtual ativado, execute:

```bash
streamlit run app.py
```

### Acessar o dashboard

Após a execução do comando, o Streamlit exibirá mensagens semelhantes a:

```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

O navegador padrão será aberto automaticamente. Caso não ocorra, acesse manualmente:

```
http://localhost:8501
```

### Encerrar a aplicação

Para encerrar o servidor, pressione `Ctrl+C` no terminal.

---

## Guia de Uso

### Filtros Globais

O painel lateral (sidebar) contém os controles globais:

1. **Seleção de Ano**: Dropdown para escolher o ano de análise (2021-2024). A alteração afeta automaticamente todas as visualizações.

2. **Informações de Coleta**: Seção informativa sobre origem e período dos dados.

### Navegação por Abas

Recomenda-se seguir a ordem das abas para uma análise completa:

1. **Caracterização**: Compreensão das variáveis disponíveis
2. **Mapas de Calor**: Identificação de padrões geográficos
3. **Estatística Descritiva**: Análise dos indicadores centrais
4. **Correlação e Concorrência**: Investigação de relações entre variáveis
5. **Análise de Outliers**: Identificação de municípios atípicos
6. **Teste de Hipóteses**: Comparação estatística entre regiões
7. **Visão Econômica**: Análise da relação PIB-conectividade

### Interação com Gráficos

Os gráficos Plotly oferecem as seguintes funcionalidades:

- **Zoom**: Rolagem do mouse ou seleção de área
- **Pan**: Arrastar com o mouse
- **Hover**: Posicionar cursor sobre elementos para exibir detalhes
- **Reset**: Botão "Reset axes" na barra de ferramentas
- **Download**: Botão de câmera para salvar imagem PNG

---

## Metodologia Estatística

### Medidas de Tendência Central e Dispersão

**Média Aritmética**
```
μ = Σxi / n
```
Representa o valor central do IBC na amostra.

**Mediana**

Valor que divide a distribuição ordenada ao meio. Mais robusta a valores extremos que a média.

**Desvio Padrão**
```
σ = √[Σ(xi - μ)² / n]
```
Quantifica a dispersão dos valores em torno da média.

**Coeficiente de Variação**
```
CV = (σ / μ) × 100
```
Medida relativa de dispersão, permite comparar variabilidade entre distribuições com escalas diferentes.

### Correlação de Pearson

O coeficiente de correlação de Pearson (r) mensura a intensidade da relação linear entre duas variáveis:

```
r = Σ[(xi - x̄)(yi - ȳ)] / √[Σ(xi - x̄)² × Σ(yi - ȳ)²]
```

Interpretação:
- r = 1: Correlação positiva perfeita
- r = 0: Ausência de correlação linear
- r = -1: Correlação negativa perfeita

No contexto da análise, correlação negativa entre HHI (concentração de mercado) e IBC sugere que mercados mais concentrados apresentam infraestrutura de menor qualidade.

### Análise de Outliers via Z-Score

O Z-Score padroniza os dados, expressando cada observação em termos de desvios padrão em relação à média:

```
Z = (X - μ) / σ
```

Classificação adotada:
- Z > 2: Municípios com conectividade significativamente acima da média
- Z < -2: Municípios com conectividade significativamente abaixo da média

Municípios com Z < -2 representam potenciais oportunidades de investimento devido à demanda reprimida.

### Teste T de Student para Amostras Independentes

Utilizado para comparar médias de duas populações (regiões):

**Hipóteses:**
- H0 (nula): μ1 = μ2 (as médias populacionais são iguais)
- H1 (alternativa): μ1 ≠ μ2 (as médias populacionais são diferentes)

**Nível de Significância:** α = 0.05 (confiança de 95%)

**Estatística de teste (Welch):**
```
t = (x̄1 - x̄2) / √(s1²/n1 + s2²/n2)
```

**Regra de Decisão:**
- Se p-valor < 0.05: Rejeita-se H0 (evidência de diferença significativa)
- Se p-valor >= 0.05: Não se rejeita H0 (sem evidência de diferença)

O teste utiliza a correção de Welch (equal_var=False) para não assumir variâncias iguais entre os grupos.

---

## Referências

### Fontes de Dados

1. ANATEL - Agência Nacional de Telecomunicações. **Índice Brasileiro de Conectividade (IBC)**. Disponível em: https://informacoes.anatel.gov.br/paineis/acessos

2. IBGE - Instituto Brasileiro de Geografia e Estatística. **Base de Municípios Brasileiros**. Disponível em: https://www.ibge.gov.br/geociencias/organizacao-do-territorio/estrutura-territorial/15761-areas-dos-municipios.html

3. IBGE - Instituto Brasileiro de Geografia e Estatística. **Produto Interno Bruto dos Estados**. Disponível em: https://www.ibge.gov.br/estatisticas/economicas/contas-nacionais/9088-produto-interno-bruto-dos-municipios.html

### Documentação Técnica

4. Streamlit Documentation. Disponível em: https://docs.streamlit.io/

5. Plotly Python Open Source Graphing Library. Disponível em: https://plotly.com/python/

6. SciPy Reference Guide. Disponível em: https://docs.scipy.org/doc/scipy/reference/

### Referências Metodológicas

7. BUSSAB, W. O.; MORETTIN, P. A. **Estatística Básica**. 9. ed. São Paulo: Saraiva, 2017.

8. TRIOLA, M. F. **Introdução à Estatística**. 12. ed. Rio de Janeiro: LTC, 2017.

---

## Solução de Problemas

### Os mapas não são exibidos

**Causa provável:** Falha no carregamento do GeoJSON externo.

**Solução:** Verifique a conexão com a internet. Os mapas utilizam dados geográficos hospedados no GitHub.

### Erro ao executar o Streamlit

**Causa provável:** Dependências não instaladas ou ambiente virtual não ativado.

**Solução:**
```bash
# Verificar se o ambiente virtual está ativo
# Windows: deve aparecer (.venv) no prompt
# Linux/macOS: deve aparecer (.venv) no prompt

# Reinstalar dependências
pip install --upgrade streamlit pandas numpy plotly scipy
```

### Teste de hipóteses retorna erro

**Causa provável:** Seleção de regiões idênticas nos dropdowns.

**Solução:** Selecione duas regiões distintas para comparação.

### Lentidão no carregamento inicial

**Causa provável:** Primeira execução requer cache dos dados.

**Solução:** O Streamlit utiliza cache para otimizar carregamentos subsequentes. A primeira execução pode levar alguns segundos adicionais.

---

## Licença

Este projeto foi desenvolvido para fins acadêmicos no âmbito da disciplina de Estatística do CIn/UFPE. Os dados utilizados são provenientes de fontes públicas (ANATEL e IBGE) e estão sujeitos às respectivas políticas de uso.

---

## Contato

Projeto de Estatística - Centro de Informática (CIn)

Universidade Federal de Pernambuco (UFPE)

---

*Documento atualizado em dezembro de 2025*
