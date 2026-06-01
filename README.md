# Predictor de Aprobación de Estudiantes 🎓

Este proyecto implementa un pipeline de Machine Learning para predecir la probabilidad de que un alumno pase de curso, basado en su asistencia, participación y nota de la primera actividad. El proyecto es parte de la especialidad de Inteligencia Artificial.

## Estructura del Proyecto
- `app/`: Interfaz web construida con Streamlit.
- `data/`: Dataset de entrada (`alumnos.csv`).
- `models/`: Modelo entrenado exportado (`modelo_pipeline.pkl`).
- `src/`: Scripts de entrenamiento y utilidades.
- `main.py`: Orquestador principal que entrena el modelo y despliega la app vía Ngrok.

## Cómo ejecutar
1. Instalar las dependencias: `pip install -r requirements.txt`
2. Configurar el token de Ngrok en las variables de entorno: `set NGROK_TOKEN=3ENx0cEAJCj21AMfLIoUdxoSxfQ_6N6nr1MwyD7EjMQ34Der1`
3. Ejecutar la aplicación: `py main.py`