# -*- coding: utf-8 -*-
"""
Machine Learning Mathematical & Heuristic Utilities.
Calculates cosine similarity and sub-score metrics for attraction ranking.
"""
import numpy as np

def calculate_cosine_similarity(vec_a, vec_b):
    """
    Calculates cosine similarity between two feature vectors.
    Returns float in range [0.0, 1.0].
    """
    a = np.asarray(vec_a, dtype=np.float64)
    b = np.asarray(vec_b, dtype=np.float64)
    
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    similarity = np.dot(a, b) / (norm_a * norm_b)
    # Cosine similarity for non-negative vectors is in [0, 1]
    return float(np.clip(similarity, 0.0, 1.0))

def calculate_rating_score(rating):
    """
    Normalizes 1.0 - 5.0 star rating to 0.0 - 1.0 scale.
    """
    if rating is None or rating <= 0:
        return 0.5
    # Normalizing: (rating - 3.0) / 2.0 or direct linear mapping rating / 5.0
    # Direct 0-1 linear scaling:
    return float(np.clip(rating / 5.0, 0.0, 1.0))

def calculate_popularity_score(popularity):
    """
    Maps categorical popularity ('High', 'Medium', 'Low') to numeric score.
    """
    pop_map = {
        'High': 1.0,
        'Medium': 0.70,
        'Low': 0.40
    }
    return pop_map.get(str(popularity).strip().capitalize(), 0.60)

def calculate_budget_score(entry_fee, budget_per_person_per_day):
    """
    Computes budget fitness score for an attraction.
    Free attractions get maximum score (1.0), low cost gets high score,
    and high cost items relative to budget get progressively penalised.
    """
    if entry_fee == 0 or entry_fee is None:
        return 1.0
    
    daily_budget = max(budget_per_person_per_day or 1000.0, 500.0)
    fee_ratio = entry_fee / daily_budget
    
    if fee_ratio <= 0.05:  # <5% of daily budget
        return 0.95
    elif fee_ratio <= 0.15: # <15% of daily budget
        return 0.80
    elif fee_ratio <= 0.30: # <30% of daily budget
        return 0.60
    elif fee_ratio <= 0.60:
        return 0.40
    else:
        return 0.20

def calculate_duration_score(visit_duration, pace='Moderate'):
    """
    Evaluates duration compatibility with user travel pace.
    """
    duration = visit_duration or 1.5
    if pace == 'Relaxed':
        # Prefers medium-to-long scenic visits
        if 1.5 <= duration <= 3.0:
            return 1.0
        elif duration < 1.5:
            return 0.75
        else:
            return 0.60
    elif pace == 'Fast-paced':
        # Prefers quicker, bite-sized attractions
        if duration <= 1.5:
            return 1.0
        elif duration <= 2.5:
            return 0.75
        else:
            return 0.50
    else: # Moderate
        if 1.0 <= duration <= 2.5:
            return 1.0
        else:
            return 0.80
