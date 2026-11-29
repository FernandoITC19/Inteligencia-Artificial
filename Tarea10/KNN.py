# KNN - Clasificador de K vecinos más cercanos
# Dataset: Adult (censo de EE. UU.) - predecir si una persona gana más de 50K al año

from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Cargar el dataset (se descarga la primera vez, necesita internet)
adult = fetch_openml('adult', version=2, as_frame=True)

# Usamos solo las columnas numéricas (sin fnlwgt)
X = adult.data.select_dtypes(include='number').drop(columns='fnlwgt', errors='ignore')
y = adult.target

print("Total de registros:", X.shape[0])
print("Variables:", list(X.columns))
print(y.value_counts())

# 2. Dividir en entrenamiento (80%) y prueba (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Escalar los datos
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 4. Entrenar KNN con K = 5
knn = KNeighborsClassifier(n_neighbors=5, metric='euclidean')
knn.fit(X_train, y_train)

# 5. Predecir y evaluar
y_pred = knn.predict(X_test)
print("\nAccuracy con k = 5:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print(classification_report(y_test, y_pred))

# 6. Probar otros valores de K
for k in [1, 3, 5, 7, 9, 11, 15, 21]:
    modelo = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
    modelo.fit(X_train, y_train)
    acc = accuracy_score(y_test, modelo.predict(X_test))
    print(f"k = {k:>2}  ->  accuracy = {acc * 100:.2f}%")