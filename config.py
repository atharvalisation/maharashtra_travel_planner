# -*- coding: utf-8 -*-
"""
Configuration settings for Maharashtra Smart AI Travel Itinerary Planner.
Supports both MySQL and SQLite database backends with automatic fallback.
"""
import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Flask Settings
    SECRET_KEY = os.environ.get('SECRET_KEY', 'maharashtra-smart-travel-ai-secret-key-2026')
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)
    
    # Database Configuration
    # Supports MySQL or falls back gracefully to SQLite for instant local execution
    DEFAULT_SQLITE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'maharashtra_travel.db')}"
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', DEFAULT_SQLITE_URI)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_recycle': 280,
        'pool_pre_ping': True
    } if 'mysql' in SQLALCHEMY_DATABASE_URI else {}

    # ML Recommendation System Weights (Sum to 1.00)
    ML_WEIGHTS = {
        'interest_similarity': 0.35,  # Cosine similarity on user interest vector
        'rating': 0.20,               # Normalized attraction rating (0-5 -> 0-1)
        'popularity': 0.10,           # High=1.0, Medium=0.65, Low=0.35
        'budget_fit': 0.15,           # Free=1.0, Budget=0.85, Mid=0.6, Expensive=0.3
        'time_fit': 0.10,             # Duration compatibility with available hours
        'route_proximity': 0.10       # Proximity penalty / bonus relative to cluster
    }

    # 11-Dimensional Feature Dimension Vector
    FEATURE_DIMENSIONS = [
        'nature',
        'adventure',
        'history',
        'religious',
        'beach',
        'wildlife',
        'food',
        'shopping',
        'photography',
        'relaxation',
        'family'
    ]

    # Travel Companions heuristic adjustments
    TRAVEL_TYPE_BIAS = {
        'Solo': {'adventure': 0.2, 'photography': 0.2, 'relaxation': 0.1},
        'Couple': {'relaxation': 0.25, 'photography': 0.2, 'food': 0.15},
        'Family': {'family': 0.3, 'relaxation': 0.15, 'food': 0.15, 'adventure': -0.1},
        'Friends': {'adventure': 0.25, 'photography': 0.2, 'food': 0.15, 'nature': 0.15}
    }

    # Pace Configuration (attractions per day)
    PACE_CONFIG = {
        'Relaxed': {'max_attractions': 2, 'preferred_duration_max': 2.5, 'break_min': 60},
        'Moderate': {'max_attractions': 3, 'preferred_duration_max': 2.0, 'break_min': 45},
        'Fast-paced': {'max_attractions': 4, 'preferred_duration_max': 1.5, 'break_min': 30}
    }

    # Typical daily budget splits (indicative percentages)
    BUDGET_SPLIT = {
        'stay': 0.40,
        'food': 0.25,
        'activities_entry': 0.20,
        'transport': 0.15
    }

    # Data file path
    DATASET_JSON_PATH = os.path.join(BASE_DIR, 'data', 'maharashtra_travel_data.json')
