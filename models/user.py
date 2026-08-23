# -*- coding: utf-8 -*-
"""
SQLAlchemy Models for User, User Preferences, and Favorites.
Includes Flask-Login UserMixin integration and bcrypt hashing.
"""
from datetime import datetime
from database.db import db
from flask_login import UserMixin
import bcrypt

class User(db.Model, UserMixin):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='user')  # 'admin' or 'user'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    preferences = db.relationship('UserPreference', backref='user', uselist=False, cascade='all, delete-orphan')
    trips = db.relationship('Trip', backref='user', cascade='all, delete-orphan', lazy=True)
    favorites = db.relationship('Favorite', backref='user', cascade='all, delete-orphan', lazy=True)
    feedbacks = db.relationship('UserFeedback', backref='user', cascade='all, delete-orphan', lazy=True)

    # Flask-Login ID property
    def get_id(self):
        return str(self.user_id)

    @property
    def is_admin(self):
        return self.role == 'admin'

    def set_password(self, password):
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    def check_password(self, password):
        if not self.password_hash:
            return False
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class UserPreference(db.Model):
    __tablename__ = 'user_preferences'

    preference_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False, unique=True)
    nature = db.Column(db.Float, default=0.5)
    adventure = db.Column(db.Float, default=0.5)
    history = db.Column(db.Float, default=0.5)
    religious = db.Column(db.Float, default=0.5)
    beach = db.Column(db.Float, default=0.5)
    wildlife = db.Column(db.Float, default=0.5)
    food = db.Column(db.Float, default=0.5)
    shopping = db.Column(db.Float, default=0.5)
    photography = db.Column(db.Float, default=0.5)
    relaxation = db.Column(db.Float, default=0.5)
    family = db.Column(db.Float, default=0.5)

    def get_vector(self):
        return [
            float(self.nature or 0.0),
            float(self.adventure or 0.0),
            float(self.history or 0.0),
            float(self.religious or 0.0),
            float(self.beach or 0.0),
            float(self.wildlife or 0.0),
            float(self.food or 0.0),
            float(self.shopping or 0.0),
            float(self.photography or 0.0),
            float(self.relaxation or 0.0),
            float(self.family or 0.0)
        ]

    def to_dict(self):
        return {
            'nature': self.nature,
            'adventure': self.adventure,
            'history': self.history,
            'religious': self.religious,
            'beach': self.beach,
            'wildlife': self.wildlife,
            'food': self.food,
            'shopping': self.shopping,
            'photography': self.photography,
            'relaxation': self.relaxation,
            'family': self.family
        }

class Favorite(db.Model):
    __tablename__ = 'favorites'

    favorite_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False)
    attraction_id = db.Column(db.Integer, db.ForeignKey('attractions.attraction_id', ondelete='CASCADE'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    attraction = db.relationship('Attraction')

    def to_dict(self):
        return {
            'favorite_id': self.favorite_id,
            'user_id': self.user_id,
            'attraction_id': self.attraction_id,
            'attraction_name': self.attraction.name if self.attraction else '',
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
