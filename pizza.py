import streamlit as st

FARINE={"Caputo blu (00)":{"idratazione_consigliata": 55, "idratazione_max": 62},
        "Caputo Pizzeria (00)":{"idratazione_consigliata": 60, "idratazione_max": 68},
        "Caputo Nuvola":{"idratazione_consigliata": 65, "idratazione_max": 75},
        "Caputo Rossa":{"idratazione_consigliata": 68, "idratazione_max": 78},
        "Farina Generica":{"idratazione_consigliata": 55, "idratazione_max": 65}
}



st.title("🍕 Calcolatore Dosi Pizza")
st.markdown("Inserisci i parametri e calcola gli ingredienti perfetti per il tuo impasto!")

def peso_totale(stagliatura, numero_pizze):
    return stagliatura * numero_pizze

def calcola_dosi(grammi, idratazione):
    acqua = int((grammi * idratazione) / 100)
    lievito = int((grammi * 2.5) / 1000)
    sale = int((grammi * 16) / 1000)
    return acqua, lievito, sale

def calcola_lievito(farina, idratazione, temperatura, tempo):
    return((((farina * 23) / idratazione) / tempo) / temperatura)



st.subheader("⚙️ Parametri")
col1, col2 = st.columns(2)
with col1:
    farina_scelta= st.selectbox("Scegli la farina:", list(FARINE.keys()))
    stagliatura = st.number_input("Stagliatura in grammi:", min_value=100, max_value=500, value=280)
    numero_pizze = st.number_input("Quante pizze vuoi:", min_value=1, max_value=50, value=4)
    
with col2:
    temperatura = st.number_input("Temperatura ambiente °C:", min_value=0, max_value=50, value=20)
    tempo = st.number_input("Ore di lievitazione:", min_value=1, max_value=72, value=8)
    idratazione = st.number_input("Idratazione %:", min_value=50, max_value=100, value=68)

if st.button("🍕 Calcola"):
    idratazione_max = FARINE[farina_scelta]["idratazione_max"]
    idratazione_consigliata = FARINE[farina_scelta]["idratazione_consigliata"]


    if idratazione > idratazione_max:
        st.error(f"⚠️ Attenzione! L'idratazione massima per {farina_scelta} è {idratazione_max}%. L'impasto non assorbirà più acqua!")

    if idratazione < idratazione_consigliata:
        st.warning(f"⚠️ Attenzione! L'idratazione consigliata per la {farina_scelta} è {idratazione_consigliata}%. L'impasto risulterebbe troppo tenace!")
    

    else:
        totale = peso_totale(stagliatura, numero_pizze)
        farina = int((totale * 1000) / 1680)
        acqua, lievito, sale = calcola_dosi(farina, idratazione)
        lievito_calc = calcola_lievito(farina, idratazione, temperatura, tempo)

        st.subheader("📊 Risultati")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("🌾 Farina", f"{farina} g")
        c2.metric("💧 Acqua", f"{acqua} g")
        c3.metric("🧂 Sale", f"{sale} g")
        c4.metric("🦠 Lievito", f"{lievito_calc:.2f} g")

        st.info(f"⚖️ Peso totale impasto: {totale} g")