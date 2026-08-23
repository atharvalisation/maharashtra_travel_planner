# -*- coding: utf-8 -*-
"""
AIML Recommendation Engine for Maharashtra Travel Itinerary Planner.
Combines Cosine Similarity on content vectors with multi-criteria heuristic scoring
(rating, popularity, budget fitness, pace/duration compatibility, and route proximity).
"""
import numpy as np
from config import Config
from models import Attraction, MLFeature
from ml.feature_engineering import build_user_vector
from ml.model_utils import (
    calculate_cosine_similarity,
    calculate_rating_score,
    calculate_popularity_score,
    calculate_budget_score,
    calculate_duration_score
)
from ml.explanations import generate_explanation

class RecommenderEngine:
    def __init__(self):
        self.weights = Config.ML_WEIGHTS

    def rank_attractions(self, destination_id, selected_interests=None, travel_type='Friends',
                        budget=12000.0, num_days=3, num_travelers=4, pace='Moderate',
                        user_preference_obj=None, top_n=15):
        """
        Ranks attractions in a specific destination for the given user requirements.
        
        Returns:
            list of dicts sorted by match_score descending, containing:
            - attraction details
            - match_score (0.0 to 1.0)
            - match_percentage (0 to 100)
            - sub_scores (similarity, rating, popularity, budget, duration)
            - explanation (XAI rationales)
        """
        # 1. Fetch destination attractions and ML feature vectors
        attractions = Attraction.query.filter_by(destination_id=destination_id).all()
        if not attractions:
            return []

        # 2. Compute User Preference Vector
        user_vector = build_user_vector(
            selected_interests=selected_interests,
            travel_type=travel_type,
            user_preference_obj=user_preference_obj
        )

        # Daily budget per person estimate
        daily_budget_per_person = (budget / max(num_travelers, 1)) / max(num_days, 1)

        scored_attractions = []

        for att in attractions:
            ml_feature = att.ml_feature
            att_vector = ml_feature.get_vector() if ml_feature else [0.5] * len(Config.FEATURE_DIMENSIONS)
            
            # 1. Content Cosine Similarity
            sim_score = calculate_cosine_similarity(user_vector, att_vector)
            
            # 2. Rating Quality Score
            rating_score = calculate_rating_score(att.rating)
            
            # 3. Popularity Score
            pop_score = calculate_popularity_score(att.popularity)
            
            # 4. Budget Compatibility Score
            budget_score = calculate_budget_score(att.entry_fee_inr, daily_budget_per_person)
            
            # 5. Duration Compatibility Score
            duration_score = calculate_duration_score(att.avg_visit_duration_hours, pace=pace)
            
            # 6. Route Proximity Baseline
            route_score = 0.90  # Default cluster fitness

            # Multi-criteria weighted total match score
            total_score = (
                self.weights['interest_similarity'] * sim_score +
                self.weights['rating'] * rating_score +
                self.weights['popularity'] * pop_score +
                self.weights['budget_fit'] * budget_score +
                self.weights['time_fit'] * duration_score +
                self.weights['route_proximity'] * route_score
            )

            # Generate XAI Explanation
            explanation = generate_explanation(
                attraction=att,
                ml_feature=ml_feature,
                user_vector=user_vector,
                match_score=total_score,
                travel_type=travel_type,
                budget_score=budget_score
            )

            scored_attractions.append({
                'attraction': att,
                'attraction_id': att.attraction_id,
                'name': att.name,
                'category': att.category,
                'rating': att.rating,
                'popularity': att.popularity,
                'entry_fee_inr': att.entry_fee_inr,
                'avg_visit_duration_hours': att.avg_visit_duration_hours,
                'opening_hours': att.opening_hours,
                'open_days': att.open_days,
                'image_url': att.image_url,
                'approx_coordinates': att.approx_coordinates,
                'match_score': round(total_score, 4),
                'match_percentage': int(round(total_score * 100)),
                'sub_scores': {
                    'similarity': round(sim_score, 3),
                    'rating': round(rating_score, 3),
                    'popularity': round(pop_score, 3),
                    'budget': round(budget_score, 3),
                    'duration': round(duration_score, 3)
                },
                'explanation': explanation
            })

        # Sort descending by match_score
        scored_attractions.sort(key=lambda x: x['match_score'], reverse=True)
        return scored_attractions[:top_n]

# Singleton instance for simple imports
recommender = RecommenderEngine()
