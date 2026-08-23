# -*- coding: utf-8 -*-
"""
Database Seeder for Maharashtra Smart AI Travel Itinerary Planner.
Populates all tourism entities, ML features, and default administrative accounts
from the authoritative data/maharashtra_travel_data.json.
"""
import json
import os
from config import Config
from models import (
    db, Destination, Attraction, Activity, Route, Restaurant, Hotel,
    MLFeature, User, UserPreference
)

def seed_all(app=None):
    """Seed the database with all 10 destinations, 80 attractions, 30 activities,
    33 routes, 30 restaurants, 30 hotels, 80 ML feature rows and default users."""
    
    json_path = Config.DATASET_JSON_PATH
    if not os.path.exists(json_path):
        print(f"Error: Dataset JSON file not found at {json_path}")
        return False

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 1. Seed Destinations (10)
    for d in data.get('destinations', []):
        existing = Destination.query.filter_by(destination_id=d['destination_id']).first()
        if not existing:
            dest = Destination(
                destination_id=d['destination_id'],
                name=d['name'],
                district=d['district'],
                region=d['region'],
                destination_type=d['destination_type'],
                ideal_duration_days=d['ideal_duration_days'],
                best_season=d['best_season'],
                approx_coordinates=d['approx_coordinates'],
                source_url=d.get('source_url'),
                image_url=d.get('image_url')
            )
            db.session.add(dest)
    db.session.commit()
    print(f"Destinations seeded: {Destination.query.count()}")

    # 2. Seed Attractions (80)
    for a in data.get('attractions', []):
        existing = Attraction.query.filter_by(attraction_id=a['attraction_id']).first()
        if not existing:
            att = Attraction(
                attraction_id=a['attraction_id'],
                destination_id=a['destination_id'],
                name=a['name'],
                description=a['description'],
                category=a['category'],
                entry_fee_inr=float(a.get('entry_fee_inr', 0.0)),
                avg_visit_duration_hours=float(a.get('avg_visit_duration_hours', 1.5)),
                opening_hours=a.get('opening_hours', '09:00-18:00'),
                open_days=a.get('open_days', 'All days'),
                rating=float(a.get('rating', 4.0)),
                popularity=a.get('popularity', 'Medium'),
                approx_coordinates=a['approx_coordinates'],
                image_url=a.get('image_url')
            )
            db.session.add(att)
    db.session.commit()
    print(f"Attractions seeded: {Attraction.query.count()}")

    # 3. Seed ML Features (80)
    for f_row in data.get('ml_features', []):
        existing = MLFeature.query.filter_by(attraction_id=f_row['attraction_id']).first()
        if not existing:
            ml_f = MLFeature(
                attraction_id=f_row['attraction_id'],
                nature_score=float(f_row.get('nature_score', 0.0)),
                adventure_score=float(f_row.get('adventure_score', 0.0)),
                history_score=float(f_row.get('history_score', 0.0)),
                religious_score=float(f_row.get('religious_score', 0.0)),
                beach_score=float(f_row.get('beach_score', 0.0)),
                wildlife_score=float(f_row.get('wildlife_score', 0.0)),
                food_score=float(f_row.get('food_score', 0.0)),
                shopping_score=float(f_row.get('shopping_score', 0.0)),
                photography_score=float(f_row.get('photography_score', 0.0)),
                relaxation_score=float(f_row.get('relaxation_score', 0.0)),
                family_score=float(f_row.get('family_score', 0.0))
            )
            db.session.add(ml_f)
    db.session.commit()
    print(f"ML Features seeded: {MLFeature.query.count()}")

    # 4. Seed Activities (30)
    for act in data.get('activities', []):
        existing = Activity.query.filter_by(activity_id=act['activity_id']).first()
        if not existing:
            activity = Activity(
                activity_id=act['activity_id'],
                destination_id=act['destination_id'],
                name=act['name'],
                description=act.get('description'),
                indicative_cost_inr=str(act.get('indicative_cost_inr', '0')),
                duration=act.get('duration', '1h'),
                difficulty=act.get('difficulty', 'Easy'),
                weather_dependency=act.get('weather_dependency', 'Medium')
            )
            db.session.add(activity)
    db.session.commit()
    print(f"Activities seeded: {Activity.query.count()}")

    # 5. Seed Routes (33)
    for r in data.get('routes', []):
        existing = Route.query.filter_by(route_id=r['route_id']).first()
        if not existing:
            route = Route(
                route_id=r['route_id'],
                destination_id=r['destination_id'],
                destination=r['destination'],
                from_attraction=r['from_attraction'],
                to_attraction=r['to_attraction'],
                distance_km=float(r['distance_km']),
                travel_time_min=int(r['travel_time_min']),
                indicative_transport_cost_inr=float(r.get('indicative_transport_cost_inr', 100.0))
            )
            db.session.add(route)
    db.session.commit()
    print(f"Routes seeded: {Route.query.count()}")

    # 6. Seed Restaurants (30)
    for rest in data.get('restaurants', []):
        existing = Restaurant.query.filter_by(restaurant_id=rest['restaurant_id']).first()
        if not existing:
            restaurant = Restaurant(
                restaurant_id=rest['restaurant_id'],
                destination_id=rest['destination_id'],
                name=rest['name'],
                cuisine=rest['cuisine'],
                indicative_meal_cost_inr=rest.get('indicative_meal_cost_inr', '300-800'),
                rating=float(rest.get('rating', 4.0)),
                destination=rest['destination'],
                price_source_type=rest.get('price_source_type')
            )
            db.session.add(restaurant)
    db.session.commit()
    print(f"Restaurants seeded: {Restaurant.query.count()}")

    # 7. Seed Hotels (30)
    for h in data.get('hotels', []):
        existing = Hotel.query.filter_by(hotel_id=h['hotel_id']).first()
        if not existing:
            hotel = Hotel(
                hotel_id=h['hotel_id'],
                destination_id=h['destination_id'],
                name=h['name'],
                type=h.get('type', 'Mid-range'),
                indicative_room_rate_per_night_inr=h.get('indicative_room_rate_per_night_inr', '3000-6000'),
                rating=float(h.get('rating', 4.0)),
                destination=h['destination'],
                price_source_type=h.get('price_source_type')
            )
            db.session.add(hotel)
    db.session.commit()
    print(f"Hotels seeded: {Hotel.query.count()}")

    # 8. Seed Default Admin & Demo User
    admin_email = 'admin@maharashtra.ai'
    if not User.query.filter_by(email=admin_email).first():
        admin = User(
            username='admin',
            email=admin_email,
            role='admin'
        )
        admin.set_password('Admin@12345')
        db.session.add(admin)
        db.session.commit()
        print("Default Admin user created: admin@maharashtra.ai / Admin@12345")

    demo_email = 'traveler@example.com'
    if not User.query.filter_by(email=demo_email).first():
        demo_user = User(
            username='maharashtra_explorer',
            email=demo_email,
            role='user'
        )
        demo_user.set_password('Traveler@123')
        db.session.add(demo_user)
        db.session.commit()

        # Add default preferences
        pref = UserPreference(
            user_id=demo_user.user_id,
            nature=0.9,
            adventure=0.8,
            photography=0.9,
            history=0.5,
            religious=0.3,
            beach=0.4,
            wildlife=0.6,
            food=0.7,
            shopping=0.4,
            relaxation=0.7,
            family=0.6
        )
        db.session.add(pref)
        db.session.commit()
        print("Default Demo user created: traveler@example.com / Traveler@123")

    return True
