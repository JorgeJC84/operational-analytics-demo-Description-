import numpy as np
import pandas as pd
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import plotly.express as px

st.set_page_config(page_title="Análisis Operacional - Demo", layout="wide")
st.title("Modelo Predictivo aplicado a Análisis Operacional (Demo)")

st.write(
    "Demo rápida con datos sintéticos por turno: predicción de evento operacional "
    "(p. ej., desviación metalúrgica / detención / pérdida de recuperación)."
)

# Sidebar - parámetros
st.sidebar.header("Parámetros")
n = st.sidebar.slider("N° registros (turnos)", 300, 5000, 1200, step=100)
seed = st.sidebar.number_input("Seed", value=42, step=1)
threshold = st.sidebar.slider("Umbral prob. evento (simulación)", 0.30, 0.80, 0.50, 0.05)

rng = np.random.default_rng(int(seed))

# Datos sintéticos (variables típicas de proceso)
df = pd.DataFrame({
    "fecha": pd.date_range(end=pd.Timestamp.today().normalize(), periods=n, freq="H"),
    "area": rng.choice(["Molienda", "Flotación", "Espesamiento"], size=n, p=[0.35, 0.5, 0.15]),
    "turno": rng.choice(["Día", "Noche"], size=n),
    "ph": rng.normal(10.2, 0.4, size=n).clip(8.5, 12.5),
    "p80_micras": rng.normal(180, 25, size=n).clip(90, 350),
    "solidos_pct": rng.normal(32, 3.0, size=n).clip(20, 45),
    "dosif_colector_gpt": rng.normal(18, 4.0, size=n).clip(5, 35),
    "dosif_espumante_gpt": rng.normal(9, 2.0, size=n).clip(2, 18),
    "energia_kwh_t": rng.normal(18, 2.5, size=n).clip(10, 28),
})

# Probabilidad latente de evento (regla simulada)
z = (
    0.015*(df["p80_micras"] - 180)
    + 0.25*np.abs(df["ph"] - 10.2)
    + 0.06*(df["energia_kwh_t"] - 18)
    + 0.03*np.abs(df["dosif_colector_gpt"] - 18)
    + 0.02*np.abs(df["solidos_pct"] - 32)
)
z += df["area"].map({"Molienda": 0.10, "Flotación": 0.00, "Espesamiento": 0.05}).astype(float)

prob = 1 / (1 + np.exp(-z))
df["evento"] = (prob > threshold).astype(int)
df["prob_evento"] = prob

st.subheader("Datos (muestra)")
st.dataframe(df.head(20), use_container_width=True)

# Features
X = df[["ph","p80_micras","solidos_pct","dosif_colector_gpt","dosif_espumante_gpt","energia_kwh_t"]]
y = df["evento"]

# Train/Test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=int(seed), stratify=y
)

# Modelo
model = RandomForestClassifier(
    n_estimators=300,
    max_depth=10,
    random_state=int(seed),
    class_weight="balanced"
)
model.fit(X_train, y_train)

pred_proba = model.predict_proba(X_test)[:,1]
pred = (pred_proba >= 0.5).astype(int)

auc = roc_auc_score(y_test, pred_proba)

col1, col2, col3 = st.columns(3)
col1.metric("AUC (test)", f"{auc:.3f}")
col2.metric("Eventos (test)", int(y_test.sum()))
col3.metric("No eventos (test)", int((1-y_test).sum()))

st.subheader("Importancia de variables")
importances = pd.DataFrame({
    "variable": X.columns,
    "importancia": model.feature_importances_
}).sort_values("importancia", ascending=False)

fig_imp = px.bar(importances, x="variable", y="importancia")
st.plotly_chart(fig_imp, use_container_width=True)

st.subheader("Matriz de confusión y reporte")
cm = confusion_matrix(y_test, pred)
st.write(cm)
st.text(classification_report(y_test, pred))

st.subheader("Monitor operativo (últimas 72 horas)")
last = df.tail(72).copy()
fig_line = px.line(last, x="fecha", y="prob_evento", color="area")
st.plotly_chart(fig_line, use_container_width=True)

st.caption("Demo con datos sintéticos para mostrar enfoque operacional + visualización.")
