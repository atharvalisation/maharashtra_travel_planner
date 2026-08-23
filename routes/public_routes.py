# -*- coding: utf-8 -*-
"""
Public and Informational Web Routes.
Landing page, Explore destinations, Destination deep-dive views, and AIML documentation.
"""
from flask import Blueprint, render_template, abort
from models import Destination, Attraction, Activity, Hotel, Restaurant, Trip, UserFeedback
from config import Config
import json
import os

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    destinations = Destination.query.all()
    # Stats
    total_destinations = len(destinations)
    total_attractions = Attraction.query.count()
    total_trips = Trip.query.count()
    feedbacks = UserFeedback.query.all()
    avg_rating = round(sum(f.rating for f in feedbacks) / len(feedbacks), 1) if feedbacks else 4.8

    return render_template('index.html',
                           destinations=destinations,
                           total_destinations=total_destinations,
                           total_attractions=total_attractions,
                           total_trips=total_trips,
                           avg_rating=avg_rating)

@public_bp.route('/explore')
def explore():
    destinations = Destination.query.all()
    regions = sorted(list({d.region for d in destinations}))
    return render_template('explore.html', destinations=destinations, regions=regions)

@public_bp.route('/destination/<int:dest_id>')
def destination_detail(dest_id):
    dest = Destination.query.get_or_404(dest_id)
    attractions = Attraction.query.filter_by(destination_id=dest_id).all()
    activities = Activity.query.filter_by(destination_id=dest_id).all()
    hotels = Hotel.query.filter_by(destination_id=dest_id).all()
    restaurants = Restaurant.query.filter_by(destination_id=dest_id).all()
    
    return render_template('destination_detail.html',
                           destination=dest,
                           attractions=attractions,
                           activities=activities,
                           hotels=hotels,
                           restaurants=restaurants)

@public_bp.route('/about')
def about():
    weights = Config.ML_WEIGHTS
    dimensions = Config.FEATURE_DIMENSIONS
    
    # Load sources & assumptions from json
    sources = []
    assumptions = []
    dict_info = []
    if os.path.exists(Config.DATASET_JSON_PATH):
        with open(Config.DATASET_JSON_PATH, 'r', encoding='utf-8') as f:
            d = json.load(f)
            sources = d.get('sources', [])
            assumptions = d.get('assumptions', [])
            dict_info = d.get('data_dictionary', [])

    return render_template('about.html',
                           weights=weights,
                           dimensions=dimensions,
                           sources=sources,
                           assumptions=assumptions,
                           dict_info=dict_info)
