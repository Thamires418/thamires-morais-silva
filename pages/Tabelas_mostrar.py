# Importar as bibliotecas

import streamlit as st
from Arquivo_carregar import carregar_arquivo


# Saudação

nome = st.session_state.get("nome_usuario", "").strip()

if nome:
    st.write(f"Olá, **{nome}**!")
else:
    st.info("Digite seu nome na barra lateral.")


# Configurar a página

st.set_page_config(
    page_title="Tabelas",
    page_icon="🔢",
    layout="wide"
)


# Título da página

st.title("Tabelas")


# Corpo da página

st.subheader("Carregue os dados")

st.write(
    """
    Selecione um arquivo no formato CSV ou XLSX.
    Os dados serão utilizados para gerar as tabelas,
    os gráficos e o relatório.
    """
)


# Upload do arquivo

upload = st.file_uploader(
    label="Carregar arquivo",
    type=["csv", "xlsx"]
)

# Verificar se o arquivo foi carregado

if upload is not None:

    try:

        # Carregar os dados
        df = carregar_arquivo(upload)

        # Salvar os dados para os gráficos e relatório
        st.session_state["dados"] = df
        st.session_state["nome_arquivo"] = upload.name

        st.success(
            f"Arquivo '{upload.name}' carregado com sucesso!"
        )


        # Informações gerais

        st.subheader("Informações do arquivo")

        coluna1, coluna2 = st.columns(2)

        coluna1.metric(
            "Quantidade de registros",
            len(df)
        )

        coluna2.metric(
            "Quantidade de colunas",
            len(df.columns)
        )

        st.divider()


        # TABELA 1: RESUMO DOS CLIENTES

        st.subheader("Resumo dos clientes")

        st.write(
            """
            A tabela apresenta uma amostra dos clientes
            e algumas informações importantes para a análise.
            """
        )

        colunas = [
            "Customer ID",
            "Age",
            "Contract",
            "Monthly Charge",
            "Customer Status"
        ]

        st.table(
            df[colunas].head(10)
        )

        st.divider()


        # TABELA 2: SITUAÇÃO DOS CLIENTES

        st.subheader("Situação dos clientes")

        st.write(
            """
            A tabela apresenta a quantidade de clientes
            em cada situação.
            """
        )

        situacao = df["Customer Status"].value_counts()

        st.table(situacao)

        st.divider()


        # TABELA 3: MOTIVOS DE CANCELAMENTO

        st.subheader("Principais motivos de cancelamento")

        st.write(
            """
            A tabela apresenta os motivos mais frequentes
            informados pelos clientes que cancelaram
            os serviços.
            """
        )

        # Selecionar somente clientes cancelados
        cancelados = df[
            df["Customer Status"] == "Churned"
        ]

        # Contar os motivos de cancelamento
        motivos = cancelados["Churn Reason"].value_counts()

        # Mostrar os dez principais motivos
        st.table(
            motivos.head(10)
        )

        st.divider()

#Inicialmete a ideia era mostrar a tabela completa além das demais, porém estava demorando um tempo considerável para carregar
        # TABELA COMPLETA
        #st.subheader("Tabela de clientes")

        #st.table(
        #    df,
        #    height=400,
        #    width="stretch"
        #)

    except Exception as erro:
        st.error(
            f"Não foi possível carregar o arquivo: {erro}"
        )

    else:
        st.info(
            "Carregue um arquivo para visualizar as tabelas."
        )