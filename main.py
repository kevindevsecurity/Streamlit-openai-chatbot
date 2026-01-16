# titulo
# input do chat
# a cada mensagem enviada:
    # mostrar a mensagem que o usuario enviou no chat
    # enviar essa mensagem para a IA responder
    # aparece na tela a resposta da IA

#Streamlit -> apenas com Python criar o front-end e back-end
# IA usada: OpenAI
# pip install openai streamlit

import streamlit as st
from openai import OpenAI

modelo_ia = OpenAI(api_key="") #só cliar e adicionar a chave da Api e pagar para usar

st.write("# Chatbot com IA")

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

texto_usuario = st.chat_input("Digite sua mensagem")

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

if texto_usuario:
    st.chat_message("user").write(texto_usuario)
    mensagem_usuario = {"role": "user","content": texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)
    # Nome
    # user
    # assistant

    # ia respondeu
    resposta_ia = modelo_ia.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-4o-mini"
    )
    #print(resposta_ia.choices[0].message.content)
    texto_resposta_ia = "Você perguntou: " + texto_usuario

    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia = {"role": "assistant","content": texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)