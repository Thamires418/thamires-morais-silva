# Importar o Streamlit
import streamlit as st

#páginas necessárias
#home = página inicial com as informações da "empresa"
#tabelas = página com a tabela
#gráficos = página contendo os gráficos
#relatórios = página do relatório com a possibilidade de fazer o dowload do relatório

st.set_page_config(
    page_title="Análise",
    page_icon="📊",
    layout="wide"
)

#campo para o nome do usuário


# Variáveis usadas para compartilhar o arquivo entre as páginas
if "dados" not in st.session_state:
    st.session_state["dados"] = None

if "nome_arquivo" not in st.session_state:
    st.session_state["nome_arquivo"] = None

# Campo para o nome do usuário na barra lateral
st.sidebar.subheader("Identificação")

st.sidebar.text_input(
    label="Usuário:",
    key="nome_usuario",
    placeholder="Digite seu nome:"
)



#Critério pré definido do projeto

pg=st.navigation(
    [
        st.Page(page='./pages/home.py',title='Home',icon='🎯'),
        #st.Page(page='./pages/Dados_upload.py',title='Carregar Dados',icon='📁'),
        st.Page(page='./pages/Tabelas_mostrar.py',title='Tabelas',icon='🔢'),
        st.Page(page='./pages/Graficos_mostrar.py',title='Gráficos',icon='📊'),
        st.Page(page='./pages/Relatorio_mostrar.py',title='Relatório',icon='📋'),

    ]

)

pg.run()