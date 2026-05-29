import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 1. Crear dataset
data = {
 "asistencia": [95, 80, 60, 45, 90, 70, 55, 85, 40, 100, 76, 68, 50, 88, 92, 35, 62, 73, 81, 58, 47, 96, 89, 67, 52, 77, 91, 43, 84, 69],
 "participacion": [5, 4, 3, 2, 5, 3, 2, 4, 1, 5, 4, 3, 2, 5, 4, 1, 3, 4, 4, 2, 2, 5, 4, 3, 2, 4, 5, 1, 4, 3],
 "nota_actividad_1": [6.5, 5.8, 4.2, 3.1, 6.8, 4.5, 3.8, 5.9, 2.9, 7.0,5.2, 4.0, 3.5, 6.1, 6.4, 2.5, 4.4, 5.1, 5.7, 3.9, 3.0, 6.9, 6.0, 4.3, 3.7, 5.4, 6.6, 2.8, 5.8, 4.6],
 "pasa_curso": [1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0,0, 1, 1, 1, 0, 1, 1, 0, 1, 1]
}

df = pd.DataFrame(data)
X = df[["asistencia", "participacion", "nota_actividad_1"]]
y = df["pasa_curso"]

# 3. Separar entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

# 4. Crear pipeline
pipeline = Pipeline([
("scaler", StandardScaler()),
("model", LogisticRegression())
])

# 5. Entrenar modelo
pipeline.fit(X_train, y_train)

# 6. Evaluar modelo
y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nMatriz de confusión:\n", confusion_matrix(y_test, y_pred))
print("\nReporte de clasificación:\n", classification_report(y_test, y_pred))

# 7. Guardar modelo en la carpeta correcta
os.makedirs("models", exist_ok=True)
joblib.dump(pipeline, "models/modelo_pipeline.pkl")
print("\nModelo guardado en models/modelo_pipeline.pkl")