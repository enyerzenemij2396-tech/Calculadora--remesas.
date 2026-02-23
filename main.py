import streamlit as st
st.title("Calculadora de Remesas 🇨🇴 ➡️ 🇻🇪")
tasa = 7.21
pesos = st.number_input("Cantidad en Pesos (COP):", min_value=0.0, value=50000.0)
bolivares = pesos / tasa
st.header(f"Recibes: {bolivares:,.2f} VES")
st.info(f"Tasa: 1 BS = {tasa} COP")
