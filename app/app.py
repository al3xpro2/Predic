import streamlit as st
import joblib
import pandas as pd

# Cargar modelo entrenado desde la carpeta models
try:
    model = joblib.load("models/modelo_pipeline.pkl")
except FileNotFoundError:
    st.error("Error: No se encontró el modelo. Ejecuta primero train.py")
    st.stop()

st.set_page_config(page_title="Predicción de aprobación", layout="centered")

st.title("Predicción de aprobación de estudiantes")

st.write("""
Esta aplicación predice si un estudiante tiene probabilidad de pasar de curso
según su asistencia, participación y nota en la primera actividad.
""")

st.divider()

asistencia = st.slider("Asistencia del estudiante (%)", min_value=0, max_value=100, value=75)
participacion = st.slider("Participación en clases", min_value=1, max_value=5, value=3)
nota_actividad_1 = st.number_input("Nota primera actividad", min_value=1.0, max_value=7.0, value=4.0, step=0.1)

nuevo_alumno = pd.DataFrame({
"asistencia": [asistencia],
"participacion": [participacion],
"nota_actividad_1": [nota_actividad_1]
})

st.subheader("Datos ingresados")
st.dataframe(nuevo_alumno)

if st.button("Predecir resultado"):
    prediccion = model.predict(nuevo_alumno)[0]
    probabilidad = model.predict_proba(nuevo_alumno)[0]

    prob_no_pasa = probabilidad[0]
    prob_pasa = probabilidad[1]

    if prediccion == 1:
        st.success("Resultado: El estudiante probablemente PASA de curso.")
        st.metric("Probabilidad de pasar", f"{prob_pasa * 100:.2f}%")
    else:
        st.error("Resultado: El estudiante probablemente NO pasa de curso.")
        st.metric("Probabilidad de no pasar", f"{prob_no_pasa * 100:.2f}%")

    st.divider()
    st.subheader("Orientación académica")

    if asistencia < 70:
        st.warning("La asistencia es baja. Se recomienda reforzar la asistencia a clases.")
    if participacion <= 2:
        st.warning("La participación es baja. Se recomienda mayor interacción en clases.")
    if nota_actividad_1 < 4.0:
        st.warning("La nota inicial está bajo el mínimo esperado. Se recomienda apoyo académico.")
    if asistencia >= 80 and participacion >= 4 and nota_actividad_1 >= 5.0:
        st.info("El estudiante presenta un buen perfil inicial de desempeño.")