import requests
import pandas as pd
from datetime import datetime
import os

LAT = -23.5015
LON = -47.4526

FILE_PATH = "data/raw/weather.csv"


def get_weather():
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={LAT}&longitude={LON}"
        f"&current_weather=true"
        f"&hourly=precipitation,relativehumidity_2m"
    )

    response = requests.get(url, timeout=10)
    data = response.json()

    current = data["current_weather"]
    hourly = data["hourly"]

    return {
        # 🔥 FORMATO PADRÃO (sem microsegundos)
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temp": current["temperature"],
        "wind_speed": current["windspeed"],
        "rain": hourly["precipitation"][0],
        "humidity": hourly["relativehumidity_2m"][0]
    }


def save_data(data):
    df = pd.DataFrame([data])

    # 🔥 GARANTE ORDEM DAS COLUNAS
    df = df[["datetime", "temp", "wind_speed", "rain", "humidity"]]

    file_exists = os.path.isfile(FILE_PATH)

    df.to_csv(
        FILE_PATH,
        mode="a",
        header=not file_exists,
        index=False
    )


if __name__ == "__main__":
    data = get_weather()
    save_data(data)

    print("✅ Dados coletados com sucesso!")