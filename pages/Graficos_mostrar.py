# Importar as bibliotecas
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import unicodedata

from Graficos_criar import Graficos


# Saudação
nome = st.session_state.get("nome_usuario", "").strip()

if nome:
    st.write(f"Olá, **{nome}**!")
else:
    st.info(
        "Digite seu nome no campo disponível na barra lateral."
    )

# Configurar a página
st.set_page_config(
    page_title="Gráficos",
    page_icon="📊",
    layout="wide"
)



# Título da página
st.title("Gráficos")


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


# Nome do arquivo
nome_arquivo = st.session_state.get(
    "nome_arquivo",
    "Arquivo carregado"
)

st.success(
    f"Arquivo em análise: {nome_arquivo}"
)


# Introdução
st.write(
    """
    Nesta página, apresentamos análises gráficas sobre
    o comportamento dos clientes, os cancelamentos
    e os fatores associados ao churn.
    """
)

st.divider()


# Verificar as colunas fundamentais
colunas_basicas = [
    "Customer Status",
    "Churn Label"
]

faltantes = [
    coluna
    for coluna in colunas_basicas
    if coluna not in df.columns
]

if faltantes:
    st.error(
        "Colunas necessárias não encontradas: "
        + ", ".join(faltantes)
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


# Padronizar os status
status = df["Customer Status"].map(normalizar_texto)

# Mapear os status conhecidos
mapa_status = {
    "desligado": 1,
    "churned": 1,
    "permanecido": 0,
    "stayed": 0,
    "ingressado": 0,
    "joined": 0
}

df["Cancelou"] = status.map(mapa_status)


# Verificar valores desconhecidos
desconhecidos = df.loc[
    df["Cancelou"].isna(),
    "Customer Status"
]

if not desconhecidos.empty:

    st.error(
        "Foram encontrados valores não reconhecidos "
        "na coluna 'Customer Status'."
    )

    st.write(
        desconhecidos.value_counts(dropna=False)
    )

    st.stop()


# Validar a correspondência com Churn Label
rotulos = df["Churn Label"].map(normalizar_texto)

mapa_rotulos = {
    "sim": 1,
    "yes": 1,
    "nao": 0,
    "no": 0
}

churn_rotulo = rotulos.map(mapa_rotulos)

comparaveis = churn_rotulo.notna()

divergencias = (
    df.loc[comparaveis, "Cancelou"]
    != churn_rotulo.loc[comparaveis]
).sum()

if divergencias > 0:

    st.warning(
        f"Foram encontradas {divergencias} divergências "
        "entre Customer Status e Churn Label. "
        "Confira os dados antes de interpretar os resultados."
    )


# Converter colunas numéricas
colunas_numericas = [
    "Satisfaction Score",
    "Tenure in Months",
    "Monthly Charge"
]

for coluna in colunas_numericas:

    if coluna in df.columns:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce"
        )


# Indicadores gerais
total_clientes = len(df)

total_cancelados = int(
    df["Cancelou"].sum()
)

taxa_churn = (
    total_cancelados / total_clientes * 100
    if total_clientes > 0
    else 0
)


st.subheader("Indicadores gerais")

coluna1, coluna2, coluna3 = st.columns(3)

coluna1.metric(
    "Total de registros",
    f"{total_clientes:,}".replace(",", ".")
)

coluna2.metric(
    "Clientes cancelados",
    f"{total_cancelados:,}".replace(",", ".")
)

coluna3.metric(
    "Taxa de churn",
    f"{taxa_churn:.2f}%"
)

st.divider()


# Selecionar o gráfico
grafico_selecionado = st.selectbox(
    label="Selecione o gráfico que deseja visualizar:",
    options=[
        "Situação dos clientes",
        "Categorias de cancelamento",
        "Motivos de cancelamento",
        "Churn por contrato",
        "Churn por satisfação",
        "Churn por serviço de internet",
        "Tempo de permanência",
        "Cobrança mensal por situação"
    ],
    index=None,
    placeholder="Escolha uma análise"
)


# Colunas necessárias para cada gráfico
requisitos = {

    "Situação dos clientes": [
        "Customer Status"
    ],

    "Categorias de cancelamento": [
        "Cancelou",
        "Churn Category"
    ],

    "Motivos de cancelamento": [
        "Cancelou",
        "Churn Reason"
    ],

    "Churn por contrato": [
        "Contract",
        "Cancelou"
    ],

    "Churn por satisfação": [
        "Satisfaction Score",
        "Cancelou"
    ],

    "Churn por serviço de internet": [
        "Internet Type",
        "Cancelou"
    ],

    "Tempo de permanência": [
        "Tenure in Months"
    ],

    "Cobrança mensal por situação": [
        "Monthly Charge",
        "Customer Status"
    ]
}


# Verificar a seleção
if grafico_selecionado is not None:

    colunas_necessarias = requisitos[grafico_selecionado]

    # Verificar colunas ausentes
    colunas_faltantes = [
        coluna
        for coluna in colunas_necessarias
        if coluna not in df.columns
    ]

    if colunas_faltantes:

        st.error(
            "Colunas não encontradas: "
            + ", ".join(colunas_faltantes)
        )

        st.stop()


    # Preparar dados específicos
    dados_grafico = df.copy()

    dados_grafico = dados_grafico.dropna(
        subset=colunas_necessarias
    )

    if dados_grafico.empty:

        st.warning(
            "Não existem dados válidos para gerar este gráfico."
        )

        st.stop()


    # Criar objeto da classe
    graficos = Graficos(dados_grafico)


    # Selecionar o método
    try:

        if grafico_selecionado == "Situação dos clientes":

            st.subheader("Situação dos clientes")

            fig = graficos.grafico_status()


        elif grafico_selecionado == "Categorias de cancelamento":

            st.subheader("Categorias de cancelamento")

            fig = graficos.grafico_categorias()


        elif grafico_selecionado == "Motivos de cancelamento":

            st.subheader("Principais motivos de cancelamento")

            fig = graficos.grafico_motivos()


        elif grafico_selecionado == "Churn por contrato":

            st.subheader("Taxa de churn por contrato")

            fig = graficos.grafico_contrato()


        elif grafico_selecionado == "Churn por satisfação":

            st.subheader("Taxa de churn por satisfação")

            fig = graficos.grafico_satisfacao()


        elif grafico_selecionado == "Churn por serviço de internet":

            st.subheader("Taxa de churn por tipo de internet")

            fig = graficos.grafico_internet()


        elif grafico_selecionado == "Tempo de permanência":

            st.subheader("Tempo de permanência")

            fig = graficos.histograma_permanencia()


        else:

            st.subheader("Cobrança mensal por situação")

            fig = graficos.boxplot_cobranca()


        # Mostrar o gráfico
        st.pyplot(fig)

        # Fechar a figura
        plt.close(fig)

    except ValueError as erro:

        st.warning(str(erro))

else:

    st.info(
        "Selecione uma análise para visualizar o gráfico."
    )

    if "Customer Status" not in df.columns:
        st.error(
            "A coluna 'Customer Status' não foi encontrada."
        )

    else:
        # Criar o objeto
        graficos = Graficos(df)

        # Gerar o gráfico
        fig = graficos.grafico_status()

        # Mostrar o gráfico
        st.pyplot(fig)

        # Fechar a figura
        plt.close(fig)

