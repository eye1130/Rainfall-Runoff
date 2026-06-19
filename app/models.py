from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Basin(db.Model):
    __tablename__ = 'basin'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    area = db.Column(db.Float, nullable=False)
    default_c = db.Column(db.Float, nullable=False, default=0.5)
    note = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.now)

    rainfall_data = db.relationship('RainfallData', backref='basin', lazy='dynamic')
    runoff_results = db.relationship('RunoffResult', backref='basin', lazy='dynamic')

    def __repr__(self):
        return f'<Basin {self.name}>'


class RainfallData(db.Model):
    __tablename__ = 'rainfall_data'

    id = db.Column(db.Integer, primary_key=True)
    basin_id = db.Column(db.Integer, db.ForeignKey('basin.id'), nullable=False)
    time = db.Column(db.DateTime, nullable=False)
    rainfall = db.Column(db.Float, nullable=False)
    source = db.Column(db.String(50), default='手工录入')
    created_at = db.Column(db.DateTime, default=datetime.now)


class RunoffResult(db.Model):
    __tablename__ = 'runoff_result'

    id = db.Column(db.Integer, primary_key=True)
    basin_id = db.Column(db.Integer, db.ForeignKey('basin.id'), nullable=False)
    time = db.Column(db.DateTime, nullable=False)
    rainfall = db.Column(db.Float, nullable=False)
    intensity = db.Column(db.Float, nullable=False)
    coefficient = db.Column(db.Float, nullable=False)
    runoff = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
