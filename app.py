import pickle
import os
from typing import Any

import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify

from models import db, PredictionHistory

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///heart_failure_predictions.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

# Load the trained model
MODEL_PATH = 'heart_failure_model.pkl'


def load_model() -> Any:
    if not os.path.exists(MODEL_PATH):
        return None
    with open(MODEL_PATH, 'rb') as f:
        return pickle.load(f)


@app.route('/')
def index() -> str:
    return render_template('index.html')


@app.route('/history')
def history() -> str:
    return render_template('history.html')


@app.route('/api/history')
def get_history() -> dict[str, Any]:
    try:
        records = PredictionHistory.query.order_by(PredictionHistory.timestamp.desc()).all()
        return jsonify({
            'success': True,
            'count': len(records),
            'records': [record.to_dict() for record in records]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/history/<int:record_id>', methods=['DELETE'])
def delete_history(record_id: int) -> dict[str, Any]:
    try:
        record = PredictionHistory.query.get(record_id)
        if record is None:
            return jsonify({'success': False, 'error': 'Record not found'}), 404
        
        db.session.delete(record)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Record deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@app.route('/api/predict', methods=['POST'])
def predict() -> dict[str, Any]:
    try:
        model = load_model()
        if model is None:
            return jsonify({'error': 'Model not found. Please train the model first.'}), 400

        data = request.json
        
        # Create a DataFrame with the input data
        input_data = pd.DataFrame({
            'Age': [int(data['age'])],
            'Sex': [data['sex']],
            'ChestPainType': [data['chest_pain_type']],
            'RestingBP': [int(data['resting_bp'])],
            'Cholesterol': [int(data['cholesterol'])],
            'FastingBS': [int(data['fasting_bs'])],
            'RestingECG': [data['resting_ecg']],
            'MaxHR': [int(data['max_hr'])],
            'ExerciseAngina': [data['exercise_angina']],
            'Oldpeak': [float(data['oldpeak'])],
            'ST_Slope': [data['st_slope']]
        })

        # Make prediction
        prediction = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0][1]

        result = {
            'prediction': int(prediction),
            'probability': round(float(probability) * 100, 2),
            'risk': 'High Risk' if prediction == 1 else 'Low Risk'
        }
        
        # Save prediction to database
        history_record = PredictionHistory(
            age=int(data['age']),
            sex=data['sex'],
            chest_pain_type=data['chest_pain_type'],
            resting_bp=int(data['resting_bp']),
            cholesterol=int(data['cholesterol']),
            fasting_bs=int(data['fasting_bs']),
            resting_ecg=data['resting_ecg'],
            max_hr=int(data['max_hr']),
            exercise_angina=data['exercise_angina'],
            oldpeak=float(data['oldpeak']),
            st_slope=data['st_slope'],
            prediction=int(prediction),
            probability=round(float(probability) * 100, 2),
            risk_status=result['risk']
        )
        db.session.add(history_record)
        db.session.commit()
        
        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True, port=5000)
