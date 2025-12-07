from flask import Flask, render_template, request, jsonify
import os
from models import db, PatientQuery
from tasks import submit_prediction, load_model
from utils import parse_features_from_form, parse_features_from_json

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    os.makedirs(os.path.join(BASE_DIR,'instance'), exist_ok=True)
    db.create_all()

# load model once at startup
load_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        features = parse_features_from_form(request.form)
    except Exception as e:
        return render_template('index.html', error=str(e)), 400

    try:
        pred, prob = submit_prediction(features)
    except Exception as e:
        return render_template('index.html', error="Prediction error: " + str(e)), 500

    # Guardar en la base de datos
    try:
        query = PatientQuery(
            f1=features[0], f2=features[1], f3=features[2], f4=features[3],
            f5=features[4], f6=features[5], f7=features[6], f8=features[7],
            prediction=int(pred),
            probability=float(prob)
        )
        db.session.add(query)
        db.session.commit()
    except Exception as e:
        return render_template('result.html', prediction=int(pred), probability=float(prob),
                               record_id=None, db_error=str(e)), 500

    return render_template(
        'result.html',
        prediction=int(pred),
        probability=float(prob),
        record_id=query.id
    )

@app.route('/api/predict', methods=['POST'])
def api_predict():
    if not request.is_json:
        return jsonify({'error': 'Expected application/json'}), 400
    data = request.get_json(force=True)
    try:
        features = parse_features_from_json(data.get('features', data))
    except Exception as e:
        return jsonify({'error': str(e)}), 400

    try:
        pred, prob = submit_prediction(features)
    except Exception as e:
        return jsonify({'error': 'Prediction error: ' + str(e)}), 500

    try:
        query = PatientQuery(
            f1=features[0], f2=features[1], f3=features[2], f4=features[3],
            f5=features[4], f6=features[5], f7=features[6], f8=features[7],
            prediction=int(pred),
            probability=float(prob)
        )
        db.session.add(query)
        db.session.commit()
    except Exception as e:
        return jsonify({'error': 'DB error: ' + str(e)}), 500

    return jsonify({
        'id': query.id,
        'prediction': int(pred),
        'probability': float(prob)
    }), 201

@app.route('/history')
def history():
    rows = PatientQuery.query.order_by(PatientQuery.timestamp.desc()).limit(50).all()
    return jsonify([r.as_dict() for r in rows])

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
