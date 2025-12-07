import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

os.makedirs('models', exist_ok=True)

# Generar datos sintéticos (ejemplo: 8 features numéricos)
N = 2000
rng = np.random.RandomState(42)
X = rng.normal(size=(N, 8))
# construir una etiqueta binaria dependiente de algunas features
y = (X[:,0] + 0.5*X[:,1] - 0.3*X[:,2] + rng.normal(scale=0.5, size=N) > 0).astype(int)

X = pd.DataFrame(X, columns=[f'f{i+1}' for i in range(8)])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

joblib.dump(clf, 'models/model.joblib')
print('Modelo entrenado y guardado en models/model.joblib')