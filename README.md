# Modelo Predictivo de Análisis Operacional en Planta Concentradora (Demo)

Aplicación web demostrativa desarrollada en Python y Streamlit para simular un modelo predictivo aplicado al análisis operacional de corto plazo en una planta concentradora.

El proyecto integra variables clave de proceso por turno con el objetivo de estimar la probabilidad de eventos operacionales y apoyar la toma de decisiones técnicas.

---

## 🎯 Objetivo del proyecto

Demostrar la aplicación práctica de analítica de datos y machine learning en contextos operacionales metalúrgicos, específicamente para:

- Detección temprana de desviaciones metalúrgicas  
- Identificación de eventos operacionales por turno y área  
- Apoyo al control operacional de corto plazo  

> **Nota:** Los datos utilizados son sintéticos y el proyecto tiene fines demostrativos.

---

## 🏭 Contexto operacional simulado

El modelo considera variables típicas de una planta concentradora, tales como:

- Área de proceso (Molienda, Flotación, Espesamiento)
- Turno (Día / Noche)
- pH
- P80 (micras)
- % de sólidos
- Dosificación de reactivos
- Energía específica (kWh/t)

Estas variables se integran a nivel de turno para simular condiciones operacionales reales.

---

## 🤖 Modelo predictivo

- Tipo de modelo: **Supervisado (clasificación binaria)**
- Algoritmo: **Random Forest**
- Salida del modelo:
  - Probabilidad de evento operacional
  - Clasificación evento / no evento
- Métrica de evaluación:
  - **AUC (ROC)** sobre conjunto de test

El umbral de decisión es configurable desde la interfaz.

---

## 🖥️ Aplicación web

La aplicación permite:

- Ajustar el número de registros (turnos)
- Configurar la semilla aleatoria
- Definir el umbral de probabilidad de evento
- Visualizar datos de entrada y resultados del modelo
- Analizar probabilidades de evento en tiempo real

---

## 🌐 Demo en línea

👉 **Aplicación desplegada:**  
https://operational-analytics-demo-description-branchmain-nnaagvfp8tym.streamlit.app

(No requiere instalación ni credenciales)

---

## 🛠️ Tecnologías utilizadas

- Python  
- Pandas / NumPy  
- Scikit-learn  
- Streamlit  

---

## 📂 Estructura del repositorio
operational-analytics-demo/
│
├── app.py # Aplicación Streamlit
├── requirements.txt # Dependencias del proyecto
├── README.md # Documentación
└── screenshots/ # Capturas de la aplicación


---

## 👷‍♂️ Autor

**Jorge Orlando Jeria Cortés**  
Ingeniero Civil Metalúrgico  
Especialización en Ciencia de Datos y Analítica Aplicada  
GitHub: https://github.com/JorgeJC84

---

## ⚠️ Disclaimer

Este proyecto utiliza datos sintéticos y tiene fines demostrativos.  
No representa información operacional real ni confidencial de ninguna operación minera.


## 📂 Estructura del repositorio

