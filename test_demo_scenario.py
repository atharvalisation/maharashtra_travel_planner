# -*- coding: utf-8 -*-
"""
Demonstration Scenario Verification Script
Scenario: Mahabaleshwar (Dest ID 2), 3 Days, INR 12,000 Budget, 4 Travelers (Friends),
Interests: Nature, Adventure, Photography. Daily Timing: 08:00 - 20:00, Hotel: Mid-range.
"""
from flask import Flask
from config import Config
from database.db import db
from models import Trip, User
from itinerary.optimizer import optimizer

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    print("==================================================================")
    print("Running Academic Mini-Project Demonstration Scenario")
    print("==================================================================")
    
    demo_user = User.query.filter_by(email='traveler@example.com').first()
    
    # Create persistent Trip
    trip = Trip(
        user_id=demo_user.user_id if demo_user else None,
        destination_id=2,  # Mahabaleshwar
        title="Mahabaleshwar 3-Day Nature & Adventure Escape",
        num_days=3,
        budget=12000.0,
        travel_group_type='Friends',
        num_travelers=4,
        pace='Moderate',
        daily_start_time='08:00',
        daily_end_time='20:00',
        hotel_type_preference='Mid-range',
        interests_json='["nature", "adventure", "photography"]'
    )
    db.session.add(trip)
    db.session.commit()

    itinerary_result = optimizer.create_itinerary(
        destination_id=2,
        num_days=3,
        budget=12000.0,
        travel_group_type='Friends',
        num_travelers=4,
        pace='Moderate',
        daily_start_time='08:00',
        daily_end_time='20:00',
        hotel_pref='Mid-range',
        selected_interests=['nature', 'adventure', 'photography'],
        user_preference_obj=demo_user.preferences if demo_user else None,
        trip_id=trip.trip_id,
        persist=True
    )

    print(f"\n[OK] Itinerary Created! ID: {itinerary_result.get('itinerary_id')}")
    print(f"Destination   : {itinerary_result['destination']['name']} ({itinerary_result['destination']['region']})")
    print(f"Travel Group  : {itinerary_result['travel_group_type']} ({itinerary_result['num_travelers']} travelers)")
    print(f"Duration      : {itinerary_result['num_days']} Days")
    print(f"User Budget   : INR {itinerary_result['budget']:,.2f}")
    print(f"Est Total Cost: INR {itinerary_result['budget_summary']['total_cost']:,.2f} ({itinerary_result['budget_status']})")
    print(f"Per Person    : INR {itinerary_result['budget_summary']['per_person_cost']:,.2f}")
    print(f"Selected Hotel: {itinerary_result['budget_summary']['selected_hotel_name']}")
    print(f"Budget Notes  : {itinerary_result['budget_notes']}")
    
    print("\n--- Cost Breakdown by Category ---")
    b = itinerary_result['budget_summary']
    print(f"  * Accommodation : INR {b['hotel_cost']:,.2f} ({b['category_percentages'].get('hotel', 0)}%)")
    print(f"  * Food & Dining : INR {b['food_cost']:,.2f} ({b['category_percentages'].get('food', 0)}%)")
    print(f"  * Attraction Fee: INR {b['entry_fee_cost']:,.2f} ({b['category_percentages'].get('entry_fees', 0)}%)")
    print(f"  * Activities    : INR {b['activity_cost']:,.2f} ({b['category_percentages'].get('activities', 0)}%)")
    print(f"  * Transport     : INR {b['transport_cost']:,.2f} ({b['category_percentages'].get('transport', 0)}%)")

    print("\n--- Day-by-Day Chronological Timeline ---")
    for day_num, items in itinerary_result['days_schedule'].items():
        print(f"\n[Day {day_num}]")
        for item in items:
            type_tag = f"[{item['item_type'].upper()}]".ljust(14)
            print(f"  {item['start_time']} - {item['end_time']} | {type_tag} | {item['name']} | Cost: INR {item['estimated_cost']}")
    
    print("\n==================================================================")
    print("Demo Scenario Test Completed Successfully!")
    print("==================================================================")
