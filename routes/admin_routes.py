# -*- coding: utf-8 -*-
"""
Administrative Control Panel and CRUD Routes.
Allows admin users to manage all database entities and view system analytics.
"""
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from database.db import db
from models import (
    Destination, Attraction, MLFeature, Activity, Route,
    Restaurant, Hotel, Trip, User, UserFeedback
)

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin:
            flash("Administrator access required for this resource.", "danger")
            return redirect(url_for('public.index'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@admin_required
def dashboard():
    stats = {
        'destinations_count': Destination.query.count(),
        'attractions_count': Attraction.query.count(),
        'activities_count': Activity.query.count(),
        'routes_count': Route.query.count(),
        'hotels_count': Hotel.query.count(),
        'restaurants_count': Restaurant.query.count(),
        'users_count': User.query.count(),
        'trips_count': Trip.query.count()
    }
    
    feedbacks = UserFeedback.query.order_by(UserFeedback.created_at.desc()).limit(10).all()
    recent_trips = Trip.query.order_by(Trip.created_at.desc()).limit(8).all()

    return render_template('admin/dashboard.html',
                           stats=stats,
                           feedbacks=feedbacks,
                           recent_trips=recent_trips)

# ----------------- DESTINATIONS CRUD -----------------
@admin_bp.route('/destinations')
@admin_required
def list_destinations():
    items = Destination.query.all()
    return render_template('admin/crud_list.html', entity_name='Destination', items=items)

@admin_bp.route('/destinations/add', methods=['GET', 'POST'])
@admin_required
def add_destination():
    if request.method == 'POST':
        dest = Destination(
            name=request.form['name'],
            district=request.form['district'],
            region=request.form['region'],
            destination_type=request.form['destination_type'],
            ideal_duration_days=request.form['ideal_duration_days'],
            best_season=request.form['best_season'],
            approx_coordinates=request.form['approx_coordinates'],
            source_url=request.form.get('source_url'),
            image_url=request.form.get('image_url')
        )
        db.session.add(dest)
        db.session.commit()
        flash("Destination added successfully!", "success")
        return redirect(url_for('admin.list_destinations'))
    return render_template('admin/edit_destination.html', dest=None)

@admin_bp.route('/destinations/<int:id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_destination(id):
    dest = Destination.query.get_or_404(id)
    if request.method == 'POST':
        dest.name = request.form['name']
        dest.district = request.form['district']
        dest.region = request.form['region']
        dest.destination_type = request.form['destination_type']
        dest.ideal_duration_days = request.form['ideal_duration_days']
        dest.best_season = request.form['best_season']
        dest.approx_coordinates = request.form['approx_coordinates']
        dest.source_url = request.form.get('source_url')
        dest.image_url = request.form.get('image_url')
        db.session.commit()
        flash("Destination updated successfully!", "success")
        return redirect(url_for('admin.list_destinations'))
    return render_template('admin/edit_destination.html', dest=dest)

@admin_bp.route('/destinations/<int:id>/delete', methods=['POST'])
@admin_required
def delete_destination(id):
    dest = Destination.query.get_or_404(id)
    db.session.delete(dest)
    db.session.commit()
    flash("Destination deleted successfully.", "info")
    return redirect(url_for('admin.list_destinations'))

# ----------------- ATTRACTIONS CRUD -----------------
@admin_bp.route('/attractions')
@admin_required
def list_attractions():
    items = Attraction.query.all()
    return render_template('admin/crud_list.html', entity_name='Attraction', items=items)

@admin_bp.route('/attractions/add', methods=['GET', 'POST'])
@admin_required
def add_attraction():
    destinations = Destination.query.all()
    if request.method == 'POST':
        att = Attraction(
            destination_id=int(request.form['destination_id']),
            name=request.form['name'],
            description=request.form['description'],
            category=request.form['category'],
            entry_fee_inr=float(request.form.get('entry_fee_inr', 0.0)),
            avg_visit_duration_hours=float(request.form.get('avg_visit_duration_hours', 1.5)),
            opening_hours=request.form.get('opening_hours', '09:00-18:00'),
            open_days=request.form.get('open_days', 'All days'),
            rating=float(request.form.get('rating', 4.0)),
            popularity=request.form.get('popularity', 'Medium'),
            approx_coordinates=request.form.get('approx_coordinates', '18.0,74.0'),
            image_url=request.form.get('image_url')
        )
        db.session.add(att)
        db.session.flush()

        # Add ML features
        ml_f = MLFeature(
            attraction_id=att.attraction_id,
            nature_score=float(request.form.get('nature_score', 0.5)),
            adventure_score=float(request.form.get('adventure_score', 0.5)),
            history_score=float(request.form.get('history_score', 0.5)),
            religious_score=float(request.form.get('religious_score', 0.5)),
            beach_score=float(request.form.get('beach_score', 0.5)),
            wildlife_score=float(request.form.get('wildlife_score', 0.5)),
            food_score=float(request.form.get('food_score', 0.5)),
            shopping_score=float(request.form.get('shopping_score', 0.5)),
            photography_score=float(request.form.get('photography_score', 0.5)),
            relaxation_score=float(request.form.get('relaxation_score', 0.5)),
            family_score=float(request.form.get('family_score', 0.5))
        )
        db.session.add(ml_f)
        db.session.commit()
        flash("Attraction & ML Feature Vector added successfully!", "success")
        return redirect(url_for('admin.list_attractions'))
    return render_template('admin/edit_attraction.html', att=None, destinations=destinations)

@admin_bp.route('/attractions/<int:id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_attraction(id):
    att = Attraction.query.get_or_404(id)
    destinations = Destination.query.all()
    ml_f = att.ml_feature
    if request.method == 'POST':
        att.destination_id = int(request.form['destination_id'])
        att.name = request.form['name']
        att.description = request.form['description']
        att.category = request.form['category']
        att.entry_fee_inr = float(request.form.get('entry_fee_inr', 0.0))
        att.avg_visit_duration_hours = float(request.form.get('avg_visit_duration_hours', 1.5))
        att.opening_hours = request.form.get('opening_hours', '09:00-18:00')
        att.open_days = request.form.get('open_days', 'All days')
        att.rating = float(request.form.get('rating', 4.0))
        att.popularity = request.form.get('popularity', 'Medium')
        att.approx_coordinates = request.form.get('approx_coordinates', '18.0,74.0')
        att.image_url = request.form.get('image_url')

        if not ml_f:
            ml_f = MLFeature(attraction_id=att.attraction_id)
            db.session.add(ml_f)

        ml_f.nature_score = float(request.form.get('nature_score', 0.5))
        ml_f.adventure_score = float(request.form.get('adventure_score', 0.5))
        ml_f.history_score = float(request.form.get('history_score', 0.5))
        ml_f.religious_score = float(request.form.get('religious_score', 0.5))
        ml_f.beach_score = float(request.form.get('beach_score', 0.5))
        ml_f.wildlife_score = float(request.form.get('wildlife_score', 0.5))
        ml_f.food_score = float(request.form.get('food_score', 0.5))
        ml_f.shopping_score = float(request.form.get('shopping_score', 0.5))
        ml_f.photography_score = float(request.form.get('photography_score', 0.5))
        ml_f.relaxation_score = float(request.form.get('relaxation_score', 0.5))
        ml_f.family_score = float(request.form.get('family_score', 0.5))

        db.session.commit()
        flash("Attraction & ML Feature Matrix updated!", "success")
        return redirect(url_for('admin.list_attractions'))
    return render_template('admin/edit_attraction.html', att=att, ml_f=ml_f, destinations=destinations)

@admin_bp.route('/attractions/<int:id>/delete', methods=['POST'])
@admin_required
def delete_attraction(id):
    att = Attraction.query.get_or_404(id)
    db.session.delete(att)
    db.session.commit()
    flash("Attraction deleted.", "info")
    return redirect(url_for('admin.list_attractions'))

# ----------------- HOTELS CRUD -----------------
@admin_bp.route('/hotels')
@admin_required
def list_hotels():
    items = Hotel.query.all()
    return render_template('admin/crud_list.html', entity_name='Hotel', items=items)

# ----------------- RESTAURANTS CRUD -----------------
@admin_bp.route('/restaurants')
@admin_required
def list_restaurants():
    items = Restaurant.query.all()
    return render_template('admin/crud_list.html', entity_name='Restaurant', items=items)

# ----------------- ACTIVITIES CRUD -----------------
@admin_bp.route('/activities')
@admin_required
def list_activities():
    items = Activity.query.all()
    return render_template('admin/crud_list.html', entity_name='Activity', items=items)

# ----------------- ROUTES CRUD -----------------
@admin_bp.route('/routes')
@admin_required
def list_routes():
    items = Route.query.all()
    return render_template('admin/crud_list.html', entity_name='Route', items=items)
