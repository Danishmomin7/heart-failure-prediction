from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class PredictionHistory(db.Model):
    __tablename__ = 'prediction_history'

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Patient info
    age = db.Column(db.Integer, nullable=False)
    sex = db.Column(db.String(1), nullable=False)
    chest_pain_type = db.Column(db.String(10), nullable=False)
    resting_bp = db.Column(db.Integer, nullable=False)
    cholesterol = db.Column(db.Integer, nullable=False)
    fasting_bs = db.Column(db.Integer, nullable=False)
    resting_ecg = db.Column(db.String(10), nullable=False)
    max_hr = db.Column(db.Integer, nullable=False)
    exercise_angina = db.Column(db.String(1), nullable=False)
    oldpeak = db.Column(db.Float, nullable=False)
    st_slope = db.Column(db.String(10), nullable=False)
    
    # Prediction result
    prediction = db.Column(db.Integer, nullable=False)  # 0 or 1
    probability = db.Column(db.Float, nullable=False)
    risk_status = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'age': self.age,
            'sex': self.sex,
            'chest_pain_type': self.chest_pain_type,
            'resting_bp': self.resting_bp,
            'cholesterol': self.cholesterol,
            'fasting_bs': self.fasting_bs,
            'resting_ecg': self.resting_ecg,
            'max_hr': self.max_hr,
            'exercise_angina': self.exercise_angina,
            'oldpeak': self.oldpeak,
            'st_slope': self.st_slope,
            'prediction': self.prediction,
            'probability': self.probability,
            'risk_status': self.risk_status
        }
