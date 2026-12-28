# Importar as bibliotecas
import pandas as pd
import streamlit as st
import unicodedata

#saudação

nome = st.session_state.get("nome_usuario", "").strip()

if nome:
    st.write(f"Olá, **{nome}**!")
else:
    st.info("Digite seu nome no campo disponível na barra lateral.")


# Configurar a página
st.set_page_config(
    page_title="Relatório",
    page_icon="📋",
    layout="wide"
)


# Título da página
st.title("Relatório de análise de churn")

st.write(
    """
    Nesta página, apresentamos os principais resultados
    da análise dos clientes.

    O relatório também pode ser baixado em formato TXT ao final da página.
    """
)


# Verificar se os dados foram carregados
if st.session_state.get("dados") is None:

    st.warning(
        "Acesse a página Tabelas e carregue o arquivo primeiro."
    )

    st.stop()


# Recuperar os dados
df = st.session_state["dados"].copy()

# Remover espaços extras dos nomes das colunas
df.columns = df.columns.str.strip()


# Verificar colunas utilizadas na análise
colunas_obrigatorias = [
    "Customer ID",
    "Customer Status",
    "Churn Category",
    "Churn Reason",
    "Contract",
    "Monthly Charge"
]

faltantes = [
    coluna
    for coluna in colunas_obrigatorias
    if coluna not in df.columns
]

if faltantes:

    st.error(
        "Não foi possível gerar o relatório. "
        "Colunas ausentes: " + ", ".join(faltantes)
    )

    st.stop()


# Verificar se há registros
if df.empty:

    st.warning("O arquivo enviado não possui registros.")
    st.stop()


# Verificar identificadores
if df["Customer ID"].isna().any():

    st.error(
        "Existem clientes sem identificação. "
        "Verifique a coluna Customer ID."
    )

    st.stop()


if df["Customer ID"].duplicated().any():

    st.error(
        "Existem identificadores duplicados. "
        "Verifique se o arquivo contém mais de um registro "
        "por cliente antes de calcular o churn."
    )

    st.stop()


# Função para padronizar textos
def normalizar_texto(valor):

    if pd.isna(valor):
        return ""

    texto = str(valor).strip().lower()

    texto = unicodedata.normalize(
        "NFKD",
        texto
    )

    texto = "".join(
        caractere
        for caractere in texto
        if not unicodedata.combining(caractere)
    )

    return texto


# Identificar clientes cancelados
status = df["Customer Status"].map(normalizar_texto)

mapa_status = {
    "desligado": 1,
    "churned": 1,
    "permanecido": 0,
    "stayed": 0,
    "ingressado": 0,
    "joined": 0
}

df["Cancelou"] = status.map(mapa_status)


# Verificar status desconhecidos
if df["Cancelou"].isna().any():

    st.error(
        "Existem valores não reconhecidos em Customer Status."
    )

    st.write(
        df.loc[
            df["Cancelou"].isna(),
            "Customer Status"
        ].value_counts(dropna=False)
    )

    st.stop()


# Conferir Churn Label, quando disponível
if "Churn Label" in df.columns:

    rotulos = df["Churn Label"].map(normalizar_texto)

    mapa_rotulos = {
        "sim": 1,
        "yes": 1,
        "nao": 0,
        "no": 0
    }

    churn_rotulo = rotulos.map(mapa_rotulos)

    if churn_rotulo.isna().any():

        st.error(
            "Existem valores ausentes ou não reconhecidos "
            "na coluna Churn Label."
        )

        st.stop()

    if not churn_rotulo.eq(df["Cancelou"]).all():

        st.error(
            "Customer Status e Churn Label apresentam divergências. "
            "Verifique os dados antes de gerar o relatório."
        )

        st.stop()


# Converter colunas numéricas
colunas_numericas = [
    "Monthly Charge",
    "Tenure in Months",
    "Satisfaction Score",
    "CLTV"
]

for coluna in colunas_numericas:

    if coluna in df.columns:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce"
        )


# Separar clientes cancelados
cancelados = df[
    df["Cancelou"] == 1
]


# 1. INDICADORES GERAIS

total_clientes = df["Customer ID"].nunique()

total_cancelados = cancelados["Customer ID"].nunique()

taxa_churn = (
    total_cancelados / total_clientes * 100
)


# 2. IMPACTO FINANCEIRO

receita_mensal_perdida = (
    cancelados["Monthly Charge"].sum()
)


# 3. CATEGORIAS DE CANCELAMENTO

categorias = (
    cancelados["Churn Category"]
    .dropna()
    .value_counts()
)


# 4. MOTIVOS ESPECÍFICOS

motivos = (
    cancelados["Churn Reason"]
    .dropna()
    .value_counts()
)


# 5. CHURN POR CONTRATO

contratos = (
    df.dropna(subset=["Contract"])
    .groupby("Contract")["Cancelou"]
    .mean()
    .mul(100)
    .sort_values(ascending=False)
)


# 6. CHURN POR INTERNET

if "Internet Type" in df.columns:

    internet = (
        df.dropna(subset=["Internet Type"])
        .groupby("Internet Type")["Cancelou"]
        .mean()
        .mul(100)
        .sort_values(ascending=False)
    )

else:
    internet = pd.Series(dtype=float)


# 7. OUTRAS ANÁLISES

if "Tenure in Months" in df.columns:

    permanencia_media = df["Tenure in Months"].mean()

    permanencia_cancelados = (
        cancelados["Tenure in Months"].mean()
    )

else:
    permanencia_media = float("nan")
    permanencia_cancelados = float("nan")



# Função para formatar números
def formatar_numero(valor, casas=2):

    if pd.isna(valor):
        return "Não disponível"

    return (
        f"{valor:,.{casas}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# Função para transformar agrupamentos em texto
def formatar_agrupamento(serie, percentual=False):

    if serie.empty:
        return "Informação não disponível.\n"

    linhas = []

    for categoria, valor in serie.items():

        if percentual:
            texto_valor = f"{formatar_numero(valor)}%"
        else:
            texto_valor = str(int(valor))

        linhas.append(
            f"- {categoria}: {texto_valor}"
        )

    return "\n".join(linhas) + "\n"




# GERAR O RELATÓRIO

relatorio = f"""
RELATÓRIO DE ANÁLISE DE CHURN
========================================

Arquivo analisado:
{st.session_state.get("nome_arquivo", "Arquivo enviado")}

1. RESUMO EXECUTIVO
----------------------------------------

Total de clientes: {total_clientes}

Clientes cancelados: {total_cancelados}

Taxa de churn observada: {formatar_numero(taxa_churn)}%

Cobrança mensal associada aos cancelamentos:
{formatar_numero(receita_mensal_perdida)}

A taxa apresentada corresponde à proporção
de clientes desligados na base analisada.


2. CATEGORIAS DE CANCELAMENTO
----------------------------------------

{formatar_agrupamento(categorias)}

As categorias representam os grupos gerais
dos motivos informados pelos clientes desligados.


3. PRINCIPAIS MOTIVOS DE CANCELAMENTO
----------------------------------------

{formatar_agrupamento(motivos.head(10))}

Os resultados apresentam os dez motivos
específicos mais frequentes.


4. TAXA DE CHURN POR CONTRATO
----------------------------------------

{formatar_agrupamento(contratos, percentual=True)}

Os percentuais consideram o total de clientes
de cada tipo de contrato.


5. TAXA DE CHURN POR TIPO DE INTERNET
----------------------------------------

{formatar_agrupamento(internet, percentual=True)}

Os percentuais consideram os clientes
com informação de tipo de internet disponível.


6. OUTRAS ANÁLISES
----------------------------------------

Permanência média dos clientes:
{formatar_numero(permanencia_media)} meses

Permanência média dos clientes cancelados:
{formatar_numero(permanencia_cancelados)} meses

7. CONSIDERAÇÕES FINAIS
----------------------------------------

A análise preliminar permite identificar os motivos principais informados
pelos clientes para o cancelamento.

Os resultados podem auxiliar a empresa
na definição de prioridades para investigar
problemas e desenvolver estratégias que minimizem
os cancelamentos.

Este relatório foi gerado automaticamente
com base no conjunto de dados enviado. É necessária
uma análise mais aprofundade para a tomada de decisões.
"""


# EXIBIR O RELATÓRIO

st.divider()

st.subheader("Relatório analítico")

st.code(
    relatorio,
    language=None,
    wrap_lines=True
)


# DOWNLOAD DO RELATÓRIO

st.download_button(
    label="📥 Baixar relatório em TXT",
    data=relatorio.encode("utf-8-sig"),
    file_name="relatorio_churn.txt",
    mime="text/plain",
    type="primary"
)