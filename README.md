# Predicción Médica — Proyecto Final

Aplicación Flask para predicción binaria con:
- Persistencia en SQLite (SQLAlchemy)
- Concurrencia con ThreadPoolExecutor
- API REST (`/api/predict`) y UI básica

## Ejecutar localmente

1. Crear entorno virtual (recomendado)
2. `pip install -r requirements.txt`
3. Entrenar modelo (si no existe): `python train_model.py`
4. Ejecutar: `./run.sh` o `python app.py`
5. Abrir `http://localhost:5000`

## Endpoints
- `GET /` -> formulario
- `POST /predict` -> envía formulario y muestra resultado
- `POST /api/predict` -> JSON `{ "features": [ ...8 numbers... ] }` -> devuelve JSON con id, prediction, probability
- `GET /history` -> devuelve las últimas 50 consultas (JSON)