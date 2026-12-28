# Importar o Streamlit
import streamlit as st

#Configurar a página

st.set_page_config(
    page_title='Nosso objetivo',
    page_icon=':dart:', #emoji de alvo
    layout='wide',
)

#Título da página

st.title("Nosso objetivo")

#Corpo da página

st.subheader("Transformando dados em decisões")

#objetivo da empresa

st.write(
    """
    Nosso objetivo é analisar o comportamento dos clientes de uma 
    empresa de telecomunicações, identificando os principais motivos 
    de cancelamento e os fatores relacionados ao churn.
    """
)
st.divider()

#objetivo do projeto

st.header("Sobre o projeto")

st.write(
    """
    Apresentamos tabelas, gráficos e um relatório com os 
    principais resultados da análise. A perda de clientes 
    pode afetar a receita, o crescimento e a competitividade 
    de uma empresa. Por isso, compreender quem está cancelando, 
    quais razões levam ao desligamento e quais grupos apresentam 
    maior risco é essencial para desenvolver ações e estratégias de melhoria
    que contribuam para a fidelização do cliente
    """
)

st.divider()


#o que tem nas páginas do site

st.header("Explore o dashboard")

st.markdown(
    """
    Utilize o menu lateral para acessar:
    
     - **Tabelas:** consulte os dados dos clientes e envie o arquivo CSV que será analisado;
    - **Gráficos:** explore os indicadores e padrões de churn;
    - **Relatório:** veja as conclusões e baixe o relatório em formato `.txt`.
    """
)


#Critério pré definido do projeto

st.info(
    "Digite seu nome no campo disponível na barra lateral \n\n"
    "\n\n'Utilize o carregar dados' na guia lateral para enviar o arquivo CSV. (obrigatório)"
)
