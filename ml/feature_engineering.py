# -*- coding: utf-8 -*-
"""
Machine Learning Feature Engineering Module.
Builds, scales, and transforms user input and travel context into normalized
11-dimensional preference vectors.
"""
import numpy as np
from config import Config

DIMENSIONS = Config.FEATURE_DIMENSIONS
TRAVEL_TYPE_BIAS = Config.TRAVEL_TYPE_BIAS

def build_user_vector(selected_interests=None, travel_type='Solo', user_preference_obj=None):
    """
    Constructs an 11-dimensional user preference vector in [0.0, 1.0].
    
    Args:
        selected_interests (list): List of strings e.g. ['nature', 'adventure', 'photography']
        travel_type (str): 'Solo', 'Couple', 'Family', or 'Friends'
        user_preference_obj (UserPreference): Optional stored preference object from DB.
        
    Returns:
        np.ndarray: Normalized 11-element feature vector.
    """
    # 1. Base vector initialization
    if user_preference_obj:
        vec = np.array(user_preference_obj.get_vector(), dtype=np.float64)
    else:
        # Default baseline with neutral weights
        vec = np.full(len(DIMENSIONS), 0.3, dtype=np.float64)

    # 2. Apply selected explicit interests
    if selected_interests:
        selected_set = {str(i).lower().strip() for i in selected_interests}
        for idx, dim in enumerate(DIMENSIONS):
            if dim in selected_set:
                vec[idx] = max(vec[idx], 0.95)
            elif any(dim in s or s in dim for s in selected_set):
                vec[idx] = max(vec[idx], 0.85)

    # 3. Apply Travel Companion heuristic adjustment biases
    biases = TRAVEL_TYPE_BIAS.get(travel_type, {})
    for dim, delta in biases.items():
        if dim in DIMENSIONS:
            dim_idx = DIMENSIONS.index(dim)
            vec[dim_idx] = np.clip(vec[dim_idx] + delta, 0.0, 1.0)

    # 4. Return clipped vector
    return np.clip(vec, 0.0, 1.0)

def normalize_vector(v):
    """L2 normalization of a numpy vector."""
    norm = np.linalg.norm(v)
    if norm == 0 or np.isnan(norm):
        return v
    return v / norm
