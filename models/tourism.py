# -*- coding: utf-8 -*-
"""
SQLAlchemy Models for Tourism entities:
Destination, Attraction, Activity, Route, Restaurant, Hotel.
"""
from database.db import db

class Destination(db.Model):
    __tablename__ = 'destinations'

    destination_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    district = db.Column(db.String(100), nullable=False)
    region = db.Column(db.String(100), nullable=False)
    destination_type = db.Column(db.String(150), nullable=False)
    ideal_duration_days = db.Column(db.String(20), nullable=False)
    best_season = db.Column(db.String(150), nullable=False)
    approx_coordinates = db.Column(db.String(50), nullable=False)
    source_url = db.Column(db.String(255))
    image_url = db.Column(db.String(255))

    # Relationships
    attractions = db.relationship('Attraction', backref='destination', cascade='all, delete-orphan', lazy=True)
    activities = db.relationship('Activity', backref='destination', cascade='all, delete-orphan', lazy=True)
    routes = db.relationship('Route', backref='destination_rel', cascade='all, delete-orphan', lazy=True)
    restaurants = db.relationship('Restaurant', backref='destination_rel', cascade='all, delete-orphan', lazy=True)
    hotels = db.relationship('Hotel', backref='destination_rel', cascade='all, delete-orphan', lazy=True)

    def to_dict(self):
        return {
            'destination_id': self.destination_id,
            'name': self.name,
            'district': self.district,
            'region': self.region,
            'destination_type': self.destination_type,
            'ideal_duration_days': self.ideal_duration_days,
            'best_season': self.best_season,
            'approx_coordinates': self.approx_coordinates,
            'source_url': self.source_url,
            'image_url': self.image_url,
            'attractions_count': len(self.attractions)
        }

class Attraction(db.Model):
    __tablename__ = 'attractions'

    attraction_id = db.Column(db.Integer, primary_key=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    entry_fee_inr = db.Column(db.Float, default=0.0)
    avg_visit_duration_hours = db.Column(db.Float, default=1.5)
    opening_hours = db.Column(db.String(50), default='09:00-18:00')
    open_days = db.Column(db.String(50), default='All days')
    rating = db.Column(db.Float, default=4.0)
    popularity = db.Column(db.String(20), default='Medium')
    approx_coordinates = db.Column(db.String(50), nullable=False)
    image_url = db.Column(db.String(255))

    # Relationships
    ml_feature = db.relationship('MLFeature', backref='attraction', uselist=False, cascade='all, delete-orphan')

    def to_dict(self):
        coords = [float(x.strip()) for x in self.approx_coordinates.split(',')] if ',' in self.approx_coordinates else [0.0, 0.0]
        return {
            'attraction_id': self.attraction_id,
            'destination_id': self.destination_id,
            'destination_name': self.destination.name if self.destination else '',
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'entry_fee_inr': self.entry_fee_inr,
            'avg_visit_duration_hours': self.avg_visit_duration_hours,
            'opening_hours': self.opening_hours,
            'open_days': self.open_days,
            'rating': self.rating,
            'popularity': self.popularity,
            'approx_coordinates': self.approx_coordinates,
            'latitude': coords[0],
            'longitude': coords[1],
            'image_url': self.image_url
        }

class Activity(db.Model):
    __tablename__ = 'activities'

    activity_id = db.Column(db.Integer, primary_key=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    indicative_cost_inr = db.Column(db.String(50), default='0')
    duration = db.Column(db.String(50), default='1h')
    difficulty = db.Column(db.String(50), default='Easy')
    weather_dependency = db.Column(db.String(50), default='Medium')

    def to_dict(self):
        return {
            'activity_id': self.activity_id,
            'destination_id': self.destination_id,
            'destination_name': self.destination.name if self.destination else '',
            'name': self.name,
            'description': self.description,
            'indicative_cost_inr': self.indicative_cost_inr,
            'duration': self.duration,
            'difficulty': self.difficulty,
            'weather_dependency': self.weather_dependency
        }

class Route(db.Model):
    __tablename__ = 'routes'

    route_id = db.Column(db.Integer, primary_key=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id', ondelete='CASCADE'), nullable=False)
    destination = db.Column(db.String(100), nullable=False)
    from_attraction = db.Column(db.String(150), nullable=False)
    to_attraction = db.Column(db.String(150), nullable=False)
    distance_km = db.Column(db.Float, nullable=False)
    travel_time_min = db.Column(db.Integer, nullable=False)
    indicative_transport_cost_inr = db.Column(db.Float, default=100.0)

    def to_dict(self):
        return {
            'route_id': self.route_id,
            'destination_id': self.destination_id,
            'destination': self.destination,
            'from_attraction': self.from_attraction,
            'to_attraction': self.to_attraction,
            'distance_km': self.distance_km,
            'travel_time_min': self.travel_time_min,
            'indicative_transport_cost_inr': self.indicative_transport_cost_inr
        }

class Restaurant(db.Model):
    __tablename__ = 'restaurants'

    restaurant_id = db.Column(db.Integer, primary_key=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    cuisine = db.Column(db.String(100), nullable=False)
    indicative_meal_cost_inr = db.Column(db.String(50), default='300-800')
    rating = db.Column(db.Float, default=4.0)
    destination = db.Column(db.String(100), nullable=False)
    price_source_type = db.Column(db.String(100))

    def get_avg_cost(self):
        try:
            parts = self.indicative_meal_cost_inr.replace('INR', '').replace('₹', '').strip().split('-')
            if len(parts) == 2:
                return (float(parts[0]) + float(parts[1])) / 2.0
            return float(parts[0])
        except Exception:
            return 350.0

    def to_dict(self):
        return {
            'restaurant_id': self.restaurant_id,
            'destination_id': self.destination_id,
            'destination': self.destination,
            'name': self.name,
            'cuisine': self.cuisine,
            'indicative_meal_cost_inr': self.indicative_meal_cost_inr,
            'avg_cost': self.get_avg_cost(),
            'rating': self.rating,
            'price_source_type': self.price_source_type
        }

class Hotel(db.Model):
    __tablename__ = 'hotels'

    hotel_id = db.Column(db.Integer, primary_key=True)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.destination_id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(150), nullable=False)
    type = db.Column(db.String(50), default='Mid-range')
    indicative_room_rate_per_night_inr = db.Column(db.String(50), default='3000-6000')
    rating = db.Column(db.Float, default=4.0)
    destination = db.Column(db.String(100), nullable=False)
    price_source_type = db.Column(db.String(100))

    def get_avg_rate(self):
        try:
            parts = self.indicative_room_rate_per_night_inr.replace('INR', '').replace('₹', '').strip().split('-')
            if len(parts) == 2:
                return (float(parts[0]) + float(parts[1])) / 2.0
            return float(parts[0])
        except Exception:
            return 4000.0

    def to_dict(self):
        return {
            'hotel_id': self.hotel_id,
            'destination_id': self.destination_id,
            'destination': self.destination,
            'name': self.name,
            'type': self.type,
            'indicative_room_rate_per_night_inr': self.indicative_room_rate_per_night_inr,
            'avg_rate': self.get_avg_rate(),
            'rating': self.rating,
            'price_source_type': self.price_source_type
        }
