import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# =========================
# 1. Carregar dados processados
# =========================
df = pd.read_csv("data/processed/data.csv")

# =========================
# 2. Limpeza
# =========================
df = df.dropna()

# =========================
# 3. Features e target
# =========================
X = df[["rain", "humidity", "temp", "rain_3h"]]
y = df["flood_risk"]

# =========================
# 4. Treinar modelo
# =========================
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# =========================
# 5. Salvar modelo
# =========================
joblib.dump(model, "model.pkl")

print("✅ Modelo treinado com dataset balanceado!")