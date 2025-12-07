from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class PatientQuery(db.Model):
    __tablename__ = 'patient_queries'
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    # 8 features as float
    f1 = db.Column(db.Float)
    f2 = db.Column(db.Float)
    f3 = db.Column(db.Float)
    f4 = db.Column(db.Float)
    f5 = db.Column(db.Float)
    f6 = db.Column(db.Float)
    f7 = db.Column(db.Float)
    f8 = db.Column(db.Float)
    prediction = db.Column(db.Integer)  # 0/1
    probability = db.Column(db.Float)

    def as_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'features': [self.f1,self.f2,self.f3,self.f4,self.f5,self.f6,self.f7,self.f8],
            'prediction': int(self.prediction) if self.prediction is not None else None,
            'probability': float(self.probability) if self.probability is not None else None
        }
