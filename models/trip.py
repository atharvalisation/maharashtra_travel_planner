# -*- coding: utf-8 -*-
"""
SQLAlchemy Models for Trips, Itineraries, Itinerary Items, and User Feedback.
"""
from datetime import datetime
from database.db import db

class Trip(db.Model):
    __tablename__ = 'trips'

    trip_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='SET NULL'), nullable=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    num_days = db.Column(db.Integer, default=2)
    budget = db.Column(db.Float, nullable=False)
    travel_group_type = db.Column(db.String(50), default='Friends')  # 'Solo', 'Couple', 'Family', 'Friends'
    num_travelers = db.Column(db.Integer, default=1)
    pace = db.Column(db.String(50), default='Moderate')  # 'Relaxed', 'Moderate', 'Fast-paced'
    daily_start_time = db.Column(db.String(10), default='08:00')
    daily_end_time = db.Column(db.String(10), default='20:00')
    hotel_type_preference = db.Column(db.String(50), default='Mid-range')
    interests_json = db.Column(db.Text, default='[]')  # Serialized list of selected interest tags
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    destination = db.relationship('Destination')
    itinerary = db.relationship('Itinerary', backref='trip', uselist=False, cascade='all, delete-orphan')
    feedbacks = db.relationship('UserFeedback', backref='trip', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'trip_id': self.trip_id,
            'user_id': self.user_id,
            'destination_id': self.destination_id,
            'destination_name': self.destination.name if self.destination else '',
            'title': self.title,
            'num_days': self.num_days,
            'budget': self.budget,
            'travel_group_type': self.travel_group_type,
            'num_travelers': self.num_travelers,
            'pace': self.pace,
            'daily_start_time': self.daily_start_time,
            'daily_end_time': self.daily_end_time,
            'hotel_type_preference': self.hotel_type_preference,
            'interests_json': self.interests_json,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class Itinerary(db.Model):
    __tablename__ = 'itineraries'

    itinerary_id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.trip_id', ondelete='CASCADE'), nullable=False, unique=True)
    total_estimated_cost = db.Column(db.Float, default=0.0)
    hotel_cost = db.Column(db.Float, default=0.0)
    food_cost = db.Column(db.Float, default=0.0)
    entry_fee_cost = db.Column(db.Float, default=0.0)
    activity_cost = db.Column(db.Float, default=0.0)
    transport_cost = db.Column(db.Float, default=0.0)
    budget_status = db.Column(db.String(50), default='Within Budget')  # 'Within Budget', 'Optimized', 'Over Budget'
    selected_hotel_id = db.Column(db.Integer, db.ForeignKey('hotels.hotel_id', ondelete='SET NULL'), nullable=True)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    hotel = db.relationship('Hotel')
    items = db.relationship('ItineraryItem', backref='itinerary', cascade='all, delete-orphan', lazy=True, order_by='ItineraryItem.day_number, ItineraryItem.order_index')

    def to_dict(self):
        return {
            'itinerary_id': self.itinerary_id,
            'trip_id': self.trip_id,
            'total_estimated_cost': self.total_estimated_cost,
            'hotel_cost': self.hotel_cost,
            'food_cost': self.food_cost,
            'entry_fee_cost': self.entry_fee_cost,
            'activity_cost': self.activity_cost,
            'transport_cost': self.transport_cost,
            'budget_status': self.budget_status,
            'selected_hotel_id': self.selected_hotel_id,
            'hotel_name': self.hotel.name if self.hotel else None,
            'items': [item.to_dict() for item in self.items],
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class ItineraryItem(db.Model):
    __tablename__ = 'itinerary_items'

    item_id = db.Column(db.Integer, primary_key=True)
    itinerary_id = db.Column(db.Integer, db.ForeignKey('itineraries.itinerary_id', ondelete='CASCADE'), nullable=False)
    day_number = db.Column(db.Integer, nullable=False)
    order_index = db.Column(db.Integer, nullable=False)
    item_type = db.Column(db.String(50), nullable=False)  # 'Attraction', 'Activity', 'Meal', 'Travel'
    entity_id = db.Column(db.Integer, nullable=True)
    name = db.Column(db.String(150), nullable=False)
    start_time = db.Column(db.String(10), nullable=False)
    end_time = db.Column(db.String(10), nullable=False)
    duration_hours = db.Column(db.Float, default=1.0)
    estimated_cost = db.Column(db.Float, default=0.0)
    notes = db.Column(db.Text)
    category = db.Column(db.String(100))
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'itinerary_id': self.itinerary_id,
            'day_number': self.day_number,
            'order_index': self.order_index,
            'item_type': self.item_type,
            'entity_id': self.entity_id,
            'name': self.name,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'duration_hours': self.duration_hours,
            'estimated_cost': self.estimated_cost,
            'notes': self.notes,
            'category': self.category,
            'latitude': self.latitude,
            'longitude': self.longitude
        }

class UserFeedback(db.Model):
    __tablename__ = 'user_feedback'

    feedback_id = db.Column(db.Integer, primary_key=True)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.trip_id', ondelete='CASCADE'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='SET NULL'), nullable=True)
    rating = db.Column(db.Integer, nullable=False)  # 1 to 5
    comments = db.Column(db.Text)
    feature_weights_adjusted = db.Column(db.Text)  # JSON feedback log
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'feedback_id': self.feedback_id,
            'trip_id': self.trip_id,
            'user_id': self.user_id,
            'rating': self.rating,
            'comments': self.comments,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
