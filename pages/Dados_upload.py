#importar o streamlit e o panda

import streamlit as st

import pandas as pd

#inicialmente haveria uma página especifica para o upload, decisão alterada no decorrer do projeto

#saudação

nome = st.session_state.get("nome_usuario", "").strip()

if nome:
    st.write(f"Olá, **{nome}**!")
else:
    st.info("Digite seu nome no campo disponível na barra lateral.")

#Configurar a página

st.set_page_config(
    page_title='Carregar dados',
    page_icon=':file_folder:', #emoji de arquivo
    layout='wide',
)

#Título da página

st.title("Carregar dados")

#Corpo da página

st.subheader("Selecione um arquivo no formato CSV ou XLSX. \n\n"
             "\n\nOs dados enviados serão utilizados para gerar as tabelas, os gráficos e o relatório.")

#upload do arquivo

upload = st.file_uploader(
    label='Carregar arquivo',
    type=['csv','xlsx'])


