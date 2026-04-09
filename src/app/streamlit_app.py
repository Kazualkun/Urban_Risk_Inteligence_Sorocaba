import streamlit as st
import joblib
import pandas as pd
from datetime import datetime
import os

# =========================
# 1. Carregar modelo
# =========================
model = joblib.load("model.pkl")

# =========================
# 2. UI - Título
# =========================
st.title("🌆 Risco Urbano de Alagamento - Sorocaba")
st.write("Previsão de risco de alagamento em tempo real")

# =========================
# 3. Inputs do usuário
# =========================
rain = st.slider("Chuva (mm)", 0.0, 100.0, 10.0)
humidity = st.slider("Umidade (%)", 0, 100, 70)
temp = st.slider("Temperatura (°C)", 0, 40, 25)

# 🔥 Feature derivada
rain_3h = rain * 3

st.write(f"🌧️ Chuva acumulada (3h): {rain_3h:.2f} mm")

# =========================
# 4. Previsão
# =========================
if st.button("🔍 Prever risco"):

    X = [[rain, humidity, temp, rain_3h]]

    pred = model.predict(X)
    proba = model.predict_proba(X)

    risco = proba[0][1]

    if pred[0] == 1:
        st.error(f"⚠️ Risco de alagamento ({risco:.2%})")
    else:
        st.success(f"✅ Sem risco ({risco:.2%})")

# =========================
# 5. REGISTRO DE EVENTO REAL
# =========================
st.divider()
st.subheader("📌 Registrar evento real")

st.write("Informe se houve alagamento nas condições acima")

alagamento = st.checkbox("🚨 Houve alagamento?")

event_time = st.datetime_input("🕒 Horário do evento", datetime.now())

# =========================
# 6. Salvar evento
# =========================
if st.button("💾 Salvar evento real"):

    new_data = {
        "datetime": event_time,
        "rain": rain,
        "humidity": humidity,
        "temp": temp,
        "rain_3h": rain_3h,
        "flood_risk_real": int(alagamento)
    }

    df_new = pd.DataFrame([new_data])

    file_path = "data/raw/flood_events.csv"

    if os.path.exists(file_path):
        df_new.to_csv(file_path, mode="a", header=False, index=False)
    else:
        df_new.to_csv(file_path, index=False)

    st.success("✅ Evento salvo com sucesso!")

# =========================
# 7. DEBUG (opcional)
# =========================
if st.checkbox("Mostrar últimos eventos salvos"):

    file_path = "data/raw/flood_events.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        st.dataframe(df.tail(10))
    else:
        st.warning("Nenhum evento registrado ainda.")