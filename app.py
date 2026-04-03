import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="Sistema Garçom CACIQUE", layout="centered")

# Nome do arquivo que vai guardar os pedidos
ARQUIVO_PEDIDOS = "pedidos.csv"

# Função para salvar o pedido
def salvar_pedido(mesa, item):
    novo_pedido = {
        "mesa": [mesa],
        "item": [item],
        "status": ["Pendente"],
        "horario": [datetime.now().strftime("%H:%M:%S")]
    }
    df_novo = pd.DataFrame(novo_pedido)
    
    # Se o arquivo não existir, cria com cabeçalho. Se existir, apenas adiciona a linha.
    if not os.path.isfile(ARQUIVO_PEDIDOS):
        df_novo.to_csv(ARQUIVO_PEDIDOS, index=False, sep=';', encoding='utf-8-sig')
    else:
        df_novo.to_csv(ARQUIVO_PEDIDOS, mode='a', index=False, header=False, sep=';', encoding='utf-8-sig')

st.title("🍽️ Pedido Expresso do CACIQUE")

# --- ÁREA DO GARÇOM ---
st.header("📝 Novo Pedido")
mesa = st.selectbox("Número da Mesa", [1, 2, 3, 4, 5, 10, 15])

col1, col2 = st.columns(2)

with col1:
    if st.button("🐟 Peixe Grelhado", use_container_width=True):
        salvar_pedido(mesa, "Peixe Grelhado")
        st.success(f"Peixe enviado! (Mesa {mesa})")

with col2:
    if st.button("🥤 Suco de Laranja", use_container_width=True):
        salvar_pedido(mesa, "Suco de Laranja")
        st.success(f"Suco enviado! (Mesa {mesa})")

st.divider()

# --- ÁREA DA COZINHA ---
st.header("👨‍🍳 Pedidos na Fila")

if os.path.isfile(ARQUIVO_PEDIDOS):
    df_pedidos = pd.read_csv(ARQUIVO_PEDIDOS, sep=';')
    # Mostra os pedidos mais recentes primeiro
    st.dataframe(df_pedidos.iloc[::-1], use_container_width=True)
    
    if st.button("Limpar todos os pedidos"):
        os.remove(ARQUIVO_PEDIDOS)
        st.rerun()
else:
    st.info("Nenhum pedido pendente no momento.")