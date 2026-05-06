import streamlit as st
import random

st.set_page_config(page_title="Par ou Ímpar 🎲", page_icon="🎲")

st.title("🎲 Jogo de Par ou Ímpar com Emojis")

# Escolha do jogador
escolha = st.radio("Escolha:", ["Par ✌️", "Ímpar ☝️"])

# Número do jogador
numero_jogador = st.slider("Escolha seu número (0 a 5):", 0, 5)

if st.button("Jogar 🎮"):
    numero_pc = random.randint(0, 5)
    soma = numero_jogador + numero_pc

    st.write(f"Você escolheu: {numero_jogador} 🤓")
    st.write(f"Computador escolheu: {numero_pc} 🤖")
    st.write(f"Soma: {soma}")

    if soma % 2 == 0:
        resultado = "Par ✌️"
    else:
        resultado = "Ímpar ☝️"

    st.subheader(f"Resultado: {resultado}")

    if escolha == resultado:
        st.success("Você venceu! 🎉🥳")
        st.balloons()
    else:
        st.error("Você perdeu! 😢💔")