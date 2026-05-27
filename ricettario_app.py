import streamlit as st
import json

if "mostra_form" not in st.session_state:
    st.session_state.mostra_form = False


col1, col2 = st.columns([3, 1])
with col1:
    st.title("Il mio primo ricettario")
with col2:
    if st.button("➕ Aggiungi ricetta"):
        st.session_state.mostra_form = True


with open("ricette.json", "r") as f:
    ricette = json.load(f)

seleziona_ricetta=st.selectbox("Seleziona la tua ricetta:", list(ricette.keys()))
dati = ricette[seleziona_ricetta]
st.write(f"Farina: {dati['farina']} g")
st.write(f"Acqua: {dati['acqua']} g")
st.write(f"Sale: {dati['sale']} g")
st.write(f"Lievito: {dati['lievito']} g")
st.write(f"Procedimento: {dati['procedimento']}")
seleziona_lievito=st.selectbox("Seleziona quale tipo di lievito:", dati['starter'])


if seleziona_lievito == "fresco" :
    lievito=dati['lievito']

elif seleziona_lievito == "secco":
    lievito=dati['lievito']/3

else:  
    lievito = dati['lievito'] * 3

st.write(f"Lievito ({seleziona_lievito}): {lievito:.2f} g")

if st.session_state.mostra_form:
    st.subheader("➕ Aggiungi nuova ricetta")
    nome = st.text_input("Nome ricetta:")
    farina = st.number_input("Farina (g):", min_value=0, value=1000)
    acqua = st.number_input("Acqua (g):", min_value=0, value=700)
    sale = st.number_input("Sale (g):", min_value=0, value=16)
    lievito_new = st.number_input("Lievito (g):", min_value=0, value=2)
    procedimento = st.text_area("Procedimento:")
    
    if st.button("💾 Salva ricetta"):
        ricette[nome]={"farina":farina,
                       "acqua":acqua, 
                       "sale":sale, 
                       "lievito":lievito,
                       "procedimento":procedimento,
                       "starter": ["fresco", "secco", "madre"]
        }
        with open("ricette.json","w" ) as f:
            json.dump(ricette, f, indent=4)


