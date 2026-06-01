import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Cargar los datos (desde el archivo csv en la carpeta data)
# Asegúrate de ejecutar este script desde la raíz del proyecto para que encuentre la ruta
ruta_datos = os.path.join("data", "alumnos.csv")
df = pd.read_csv(ruta_datos)

# 2. Separar variables predictoras y variable objetivo
X = df[["asistencia", "participacion", "nota_actividad_1"]]
y = df["pasa_curso"]

# 3. Dividir en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

# 4. Crear pipeline (Incluye el escalado y el modelo)
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])

# 5. Entrenar modelo de clasificación
pipeline.fit(X_train, y_train)

# 6. Evaluar el modelo
y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nMatriz de confusión:\n", confusion_matrix(y_test, y_pred))
print("\nReporte de clasificación:\n", classification_report(y_test, y_pred))

# 7. Guardar el modelo entrenado
os.makedirs("models", exist_ok=True)
ruta_modelo = os.path.join("models", "modelo_pipeline.pkl")
joblib.dump(pipeline, ruta_modelo)
print(f"\nModelo guardado exitosamente en {ruta_modelo}")