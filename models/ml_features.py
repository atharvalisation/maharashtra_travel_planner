# -*- coding: utf-8 -*-
"""
SQLAlchemy Model for Machine Learning Feature Vectors
Stores the 11 engineered content-based feature dimensions for each attraction.
"""
from database.db import db

class MLFeature(db.Model):
    __tablename__ = 'ml_features'

    feature_id = db.Column(db.Integer, primary_key=True)
    attraction_id = db.Column(db.Integer, db.ForeignKey('attractions.attraction_id', ondelete='CASCADE'), nullable=False, unique=True)
    nature_score = db.Column(db.Float, default=0.0)
    adventure_score = db.Column(db.Float, default=0.0)
    history_score = db.Column(db.Float, default=0.0)
    religious_score = db.Column(db.Float, default=0.0)
    beach_score = db.Column(db.Float, default=0.0)
    wildlife_score = db.Column(db.Float, default=0.0)
    food_score = db.Column(db.Float, default=0.0)
    shopping_score = db.Column(db.Float, default=0.0)
    photography_score = db.Column(db.Float, default=0.0)
    relaxation_score = db.Column(db.Float, default=0.0)
    family_score = db.Column(db.Float, default=0.0)

    def get_vector(self):
        """Returns the 11-dimensional feature vector as a Python list."""
        return [
            float(self.nature_score or 0.0),
            float(self.adventure_score or 0.0),
            float(self.history_score or 0.0),
            float(self.religious_score or 0.0),
            float(self.beach_score or 0.0),
            float(self.wildlife_score or 0.0),
            float(self.food_score or 0.0),
            float(self.shopping_score or 0.0),
            float(self.photography_score or 0.0),
            float(self.relaxation_score or 0.0),
            float(self.family_score or 0.0)
        ]

    def to_dict(self):
        return {
            'feature_id': self.feature_id,
            'attraction_id': self.attraction_id,
            'vector': self.get_vector(),
            'scores': {
                'nature': self.nature_score,
                'adventure': self.adventure_score,
                'history': self.history_score,
                'religious': self.religious_score,
                'beach': self.beach_score,
                'wildlife': self.wildlife_score,
                'food': self.food_score,
                'shopping': self.shopping_score,
                'photography': self.photography_score,
                'relaxation': self.relaxation_score,
                'family': self.family_score
            }
        }
