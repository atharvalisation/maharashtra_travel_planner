# -*- coding: utf-8 -*-
"""
Trip Planner Web Routes.
Handles the 3-step planning flow:
Step 1: Input Criteria (Destination, Duration, Budget, Group, Pace, Hotel, Interests)
Step 2: AIML Recommendations with multi-step loader & XAI explanations
Step 3: Interactive Itinerary (Timeline, Leaflet Map, Budget breakdown, Feedback)
"""
import json
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import current_user, login_required
from database.db import db
from models import Trip, Itinerary, ItineraryItem, Destination, UserFeedback
from ml.recommender import recommender
from itinerary.optimizer import optimizer

planner_bp = Blueprint('planner', __name__, url_prefix='/planner')

@planner_bp.route('/create', methods=['GET', 'POST'])
def create_trip():
    destinations = Destination.query.all()

    if request.method == 'POST':
        dest_id = int(request.form.get('destination_id'))
        dest = Destination.query.get_or_404(dest_id)
        
        num_days = int(request.form.get('num_days', 2))
        budget = float(request.form.get('budget', 10000.0))
        group_type = request.form.get('travel_group_type', 'Friends')
        num_travelers = int(request.form.get('num_travelers', 2))
        pace = request.form.get('pace', 'Moderate')
        start_time = request.form.get('daily_start_time', '08:00')
        end_time = request.form.get('daily_end_time', '20:00')
        hotel_pref = request.form.get('hotel_type_preference', 'Mid-range')
        
        # Selected interests from checkboxes
        interests = request.form.getlist('interests')
        title = request.form.get('title', '').strip() or f"{dest.name} {num_days}-Day Trip"

        trip = Trip(
            user_id=current_user.user_id if current_user.is_authenticated else None,
            destination_id=dest_id,
            title=title,
            num_days=num_days,
            budget=budget,
            travel_group_type=group_type,
            num_travelers=num_travelers,
            pace=pace,
            daily_start_time=start_time,
            daily_end_time=end_time,
            hotel_type_preference=hotel_pref,
            interests_json=json.dumps(interests)
        )
        db.session.add(trip)
        db.session.commit()

        return redirect(url_for('planner.recommendations', trip_id=trip.trip_id))

    # Pre-select destination if passed in query param
    selected_dest_id = request.args.get('destination_id', type=int)
    return render_template('planner/create_trip.html',
                           destinations=destinations,
                           selected_dest_id=selected_dest_id)

@planner_bp.route('/recommendations/<int:trip_id>')
def recommendations(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    interests = json.loads(trip.interests_json or '[]')
    
    pref_obj = current_user.preferences if (current_user.is_authenticated and hasattr(current_user, 'preferences')) else None

    # Compute recommendations
    ranked = recommender.rank_attractions(
        destination_id=trip.destination_id,
        selected_interests=interests,
        travel_type=trip.travel_group_type,
        budget=trip.budget,
        num_days=trip.num_days,
        num_travelers=trip.num_travelers,
        pace=trip.pace,
        user_preference_obj=pref_obj,
        top_n=15
    )

    return render_template('planner/recommendations.html',
                           trip=trip,
                           ranked_attractions=ranked,
                           interests=interests)

@planner_bp.route('/generate/<int:trip_id>', methods=['POST', 'GET'])
def generate_itinerary(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    interests = json.loads(trip.interests_json or '[]')
    pref_obj = current_user.preferences if (current_user.is_authenticated and hasattr(current_user, 'preferences')) else None

    optimizer.create_itinerary(
        destination_id=trip.destination_id,
        num_days=trip.num_days,
        budget=trip.budget,
        travel_group_type=trip.travel_group_type,
        num_travelers=trip.num_travelers,
        pace=trip.pace,
        daily_start_time=trip.daily_start_time,
        daily_end_time=trip.daily_end_time,
        hotel_pref=trip.hotel_type_preference,
        selected_interests=interests,
        user_preference_obj=pref_obj,
        trip_id=trip.trip_id,
        persist=True
    )

    flash("Your optimized smart itinerary has been generated!", "success")
    return redirect(url_for('planner.view_itinerary', trip_id=trip.trip_id))

@planner_bp.route('/itinerary/<int:trip_id>')
def view_itinerary(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if not trip.itinerary:
        # Generate if not created yet
        return redirect(url_for('planner.generate_itinerary', trip_id=trip_id))

    itinerary = trip.itinerary
    
    # Organize items by day
    days_dict = {}
    for item in itinerary.items:
        if item.day_number not in days_dict:
            days_dict[item.day_number] = []
        days_dict[item.day_number].append(item)

    # Budget Category Breakdown percentages
    total = itinerary.total_estimated_cost or 1.0
    cat_pct = {
        'hotel': round((itinerary.hotel_cost / total) * 100, 1),
        'food': round((itinerary.food_cost / total) * 100, 1),
        'entry_fees': round((itinerary.entry_fee_cost / total) * 100, 1),
        'activities': round((itinerary.activity_cost / total) * 100, 1),
        'transport': round((itinerary.transport_cost / total) * 100, 1)
    }

    # Map markers
    map_markers = []
    for item in itinerary.items:
        if item.latitude and item.longitude:
            map_markers.append({
                'name': item.name,
                'category': item.category,
                'lat': item.latitude,
                'lng': item.longitude,
                'day': item.day_number,
                'time': item.start_time
            })

    try:
        c_lat, c_lng = [float(x.strip()) for x in trip.destination.approx_coordinates.split(',')]
    except Exception:
        c_lat, c_lng = 18.0, 74.0

    return render_template('planner/itinerary.html',
                           trip=trip,
                           itinerary=itinerary,
                           days_dict=days_dict,
                           cat_pct=cat_pct,
                           map_center={'lat': c_lat, 'lng': c_lng},
                           map_markers=map_markers,
                           selected_hotel=itinerary.hotel)

@planner_bp.route('/itinerary/<int:trip_id>/edit')
def edit_itinerary(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    if not trip.itinerary:
        return redirect(url_for('planner.generate_itinerary', trip_id=trip_id))

    itinerary = trip.itinerary
    days_dict = {}
    for item in itinerary.items:
        if item.day_number not in days_dict:
            days_dict[item.day_number] = []
        days_dict[item.day_number].append(item)

    return render_template('planner/edit_itinerary.html', trip=trip, itinerary=itinerary, days_dict=days_dict)

@planner_bp.route('/itinerary/<int:trip_id>/feedback', methods=['POST'])
def submit_feedback(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    rating = int(request.form.get('rating', 5))
    comments = request.form.get('comments', '').strip()

    feedback = UserFeedback(
        trip_id=trip_id,
        user_id=current_user.user_id if current_user.is_authenticated else None,
        rating=rating,
        comments=comments
    )
    db.session.add(feedback)
    db.session.commit()

    flash("Thank you! Your feedback will help improve future AI recommendations.", "success")
    return redirect(url_for('planner.view_itinerary', trip_id=trip_id))

@planner_bp.route('/my-trips')
def my_trips():
    if current_user.is_authenticated:
        trips = Trip.query.filter_by(user_id=current_user.user_id).order_by(Trip.created_at.desc()).all()
    else:
        # Show recent guest trips in session or general samples
        trips = Trip.query.order_by(Trip.created_at.desc()).limit(10).all()

    return render_template('trips/my_trips.html', trips=trips)

@planner_bp.route('/trip/<int:trip_id>/delete', methods=['POST'])
def delete_trip(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    db.session.delete(trip)
    db.session.commit()
    flash("Trip deleted successfully.", "info")
    return redirect(url_for('planner.my_trips'))
