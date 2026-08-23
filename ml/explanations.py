# -*- coding: utf-8 -*-
"""
Explainable AI (XAI) Rationale Generator.
Translates multi-dimensional cosine similarities and heuristic scores
into human-understandable recommendation rationales.
"""
from config import Config

DIMENSIONS = Config.FEATURE_DIMENSIONS

def generate_explanation(attraction, ml_feature, user_vector, match_score, travel_type='Solo', budget_score=1.0):
    """
    Generates structured XAI rationales explaining why an attraction was recommended.
    """
    att_vector = ml_feature.get_vector() if ml_feature else [0.5]*len(DIMENSIONS)
    
    # Calculate dimensional contribution: product of user interest and attraction score
    contributions = []
    for idx, dim in enumerate(DIMENSIONS):
        u_val = user_vector[idx]
        a_val = att_vector[idx]
        contributions.append((dim, u_val * a_val, u_val, a_val))
        
    # Sort descending by contribution
    contributions.sort(key=lambda x: x[1], reverse=True)
    
    top_matches = [c[0].capitalize() for c in contributions if c[1] >= 0.35][:3]
    if not top_matches:
        top_matches = [contributions[0][0].capitalize()]

    reasons = []

    # 1. Feature match reason
    if len(top_matches) >= 2:
        reasons.append(f"Strong alignment with your interest in {top_matches[0]} and {top_matches[1]}.")
    elif len(top_matches) == 1:
        reasons.append(f"Ideal destination for {top_matches[0]} lovers.")

    # 2. Rating / Quality reason
    if attraction.rating >= 4.5:
        reasons.append(f"Top-rated attraction in this region ({attraction.rating}/5.0 rating).")
    elif attraction.popularity == 'High':
        reasons.append("One of the most iconic and highly visited landmarks in Maharashtra.")

    # 3. Budget / Cost reason
    if attraction.entry_fee_inr == 0:
        reasons.append("Free entry — maximizes your itinerary budget efficiency.")
    elif budget_score >= 0.8:
        reasons.append(f"Affordable entry fee (INR {int(attraction.entry_fee_inr)}) fits within your daily allocation.")

    # 4. Group type reason
    if travel_type == 'Friends':
        reasons.append("Great scenic spot for group activities and group photography.")
    elif travel_type == 'Family':
        reasons.append("Well-suited for family travelers with comfortable walking paths.")
    elif travel_type == 'Couple':
        reasons.append("Atmospheric and scenic spot popular with couples.")
    elif travel_type == 'Solo':
        reasons.append("Immersive spot for solo exploration and photography.")

    match_percent = int(round(match_score * 100))
    headline = f"{match_percent}% Match - Top for {' & '.join(top_matches)}"

    return {
        'headline': headline,
        'top_matching_features': top_matches,
        'reasons': reasons[:3],
        'match_percent': match_percent,
        'contributions': {c[0]: round(c[1], 2) for c in contributions}
    }
