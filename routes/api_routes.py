# -*- coding: utf-8 -*-
"""
REST API Endpoints.
Provides JSON APIs for dynamic client-side filtering, AJAX updates, and external integration.
"""
from flask import Blueprint, jsonify, request
from flask_login import current_user
from database.db import db
from models import Destination, Attraction, MLFeature, Favorite, ItineraryItem
from ml.recommender import recommender

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/destinations', methods=['GET'])
def get_destinations():
    destinations = Destination.query.all()
    return jsonify({
        'status': 'success',
        'count': len(destinations),
        'destinations': [d.to_dict() for d in destinations]
    })

@api_bp.route('/destinations/<int:dest_id>/attractions', methods=['GET'])
def get_destination_attractions(dest_id):
    attractions = Attraction.query.filter_by(destination_id=dest_id).all()
    return jsonify({
        'status': 'success',
        'destination_id': dest_id,
        'count': len(attractions),
        'attractions': [a.to_dict() for a in attractions]
    })

@api_bp.route('/recommend', methods=['POST'])
def recommend_attractions():
    data = request.get_json() or {}
    dest_id = data.get('destination_id')
    if not dest_id:
        return jsonify({'status': 'error', 'message': 'destination_id is required'}), 400

    selected_interests = data.get('interests', [])
    travel_type = data.get('travel_type', 'Friends')
    budget = float(data.get('budget', 10000.0))
    num_days = int(data.get('num_days', 2))
    num_travelers = int(data.get('num_travelers', 2))
    pace = data.get('pace', 'Moderate')

    pref_obj = current_user.preferences if (current_user.is_authenticated and hasattr(current_user, 'preferences')) else None

    ranked = recommender.rank_attractions(
        destination_id=dest_id,
        selected_interests=selected_interests,
        travel_type=travel_type,
        budget=budget,
        num_days=num_days,
        num_travelers=num_travelers,
        pace=pace,
        user_preference_obj=pref_obj,
        top_n=data.get('top_n', 15)
    )

    # Serialize for JSON
    output = []
    for r in ranked:
        output.append({
            'attraction_id': r['attraction_id'],
            'name': r['name'],
            'category': r['category'],
            'rating': r['rating'],
            'popularity': r['popularity'],
            'entry_fee_inr': r['entry_fee_inr'],
            'duration_hours': r['avg_visit_duration_hours'],
            'match_score': r['match_score'],
            'match_percentage': r['match_percentage'],
            'sub_scores': r['sub_scores'],
            'explanation': r['explanation']
        })

    return jsonify({
        'status': 'success',
        'count': len(output),
        'recommendations': output
    })

@api_bp.route('/favorites/toggle', methods=['POST'])
def toggle_favorite():
    if not current_user.is_authenticated:
        return jsonify({'status': 'error', 'message': 'Authentication required'}), 401

    data = request.get_json() or {}
    att_id = data.get('attraction_id')
    if not att_id:
        return jsonify({'status': 'error', 'message': 'attraction_id is required'}), 400

    existing = Favorite.query.filter_by(user_id=current_user.user_id, attraction_id=att_id).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
        return jsonify({'status': 'success', 'action': 'removed', 'is_favorite': False})
    else:
        fav = Favorite(user_id=current_user.user_id, attraction_id=att_id)
        db.session.add(fav)
        db.session.commit()
        return jsonify({'status': 'success', 'action': 'added', 'is_favorite': True})

@api_bp.route('/trips/<int:trip_id>/item/<int:item_id>/delete', methods=['DELETE', 'POST'])
def delete_itinerary_item(trip_id, item_id):
    item = ItineraryItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Item removed from timeline'})
