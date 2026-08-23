# -*- coding: utf-8 -*-
"""
Comprehensive Flask Test Suite for Maharashtra Smart AI Travel Planner.
Tests all public routes, auth, AI planner pipeline, PDF export, JSON export, and API endpoints.
"""
import io
import json
from app import create_app
from database.db import db
from models import Destination, User, Trip

def run_tests():
    app = create_app()
    app.config['TESTING'] = True
    client = app.test_client()

    print("==================================================================")
    print("Executing Maharashtra AI Travel Planner Full System Test Suite")
    print("==================================================================")

    # 1. Test Public Routes
    print("\n[1/7] Testing Public Web Pages...")
    r = client.get('/')
    assert r.status_code == 200, f"Failed GET / (status {r.status_code})"
    assert b"Maharashtra" in r.data
    print("  [OK] GET / (Home Landing Page) -> 200 OK")

    r = client.get('/explore')
    assert r.status_code == 200
    print("  [OK] GET /explore (Destination Catalog) -> 200 OK")

    r = client.get('/destination/2') # Mahabaleshwar
    assert r.status_code == 200
    assert b"Mahabaleshwar" in r.data
    print("  [OK] GET /destination/2 (Mahabaleshwar Detail) -> 200 OK")

    r = client.get('/about')
    assert r.status_code == 200
    assert b"Cosine Similarity" in r.data
    print("  [OK] GET /about (AIML Documentation) -> 200 OK")

    # 2. Test Auth Pages
    print("\n[2/7] Testing Authentication Routes...")
    r = client.get('/auth/login')
    assert r.status_code == 200
    print("  [OK] GET /auth/login -> 200 OK")

    r = client.get('/auth/register')
    assert r.status_code == 200
    print("  [OK] GET /auth/register -> 200 OK")

    # 3. Test REST API Endpoints
    print("\n[3/7] Testing REST JSON APIs...")
    r = client.get('/api/destinations')
    assert r.status_code == 200
    data = json.loads(r.data)
    assert data['status'] == 'success'
    assert data['count'] == 10
    print("  [OK] GET /api/destinations -> 200 OK (10 destinations returned)")

    r = client.post('/api/recommend', json={
        'destination_id': 2,
        'interests': ['nature', 'adventure', 'photography'],
        'travel_type': 'Friends',
        'budget': 12000.0,
        'num_days': 3,
        'num_travelers': 4,
        'pace': 'Moderate'
    })
    assert r.status_code == 200
    rec_data = json.loads(r.data)
    assert rec_data['status'] == 'success'
    assert len(rec_data['recommendations']) > 0
    top_name = rec_data['recommendations'][0]['name']
    top_score = rec_data['recommendations'][0]['match_percentage']
    print(f"  [OK] POST /api/recommend -> 200 OK (Top: {top_name} with {top_score}% match)")

    # 4. Test Trip Planner Flow
    print("\n[4/7] Testing 3-Step Trip Planner Pipeline...")
    # Step 1: Create Trip
    r = client.post('/planner/create', data={
        'destination_id': 2,
        'title': 'Test Mahabaleshwar Weekend',
        'num_days': 3,
        'budget': 12000.0,
        'travel_group_type': 'Friends',
        'num_travelers': 4,
        'pace': 'Moderate',
        'daily_start_time': '08:00',
        'daily_end_time': '20:00',
        'hotel_type_preference': 'Mid-range',
        'interests': ['nature', 'adventure', 'photography']
    }, follow_redirects=False)
    assert r.status_code == 302
    redirect_url = r.headers['Location']
    print(f"  [OK] Step 1: POST /planner/create -> Redirect to {redirect_url}")

    # Extract trip_id from redirect URL
    trip_id = int(redirect_url.split('/')[-1])

    # Step 2: Recommendations Page
    r = client.get(f'/planner/recommendations/{trip_id}')
    assert r.status_code == 200
    assert b"Ranked Recommendations" in r.data
    print(f"  [OK] Step 2: GET /planner/recommendations/{trip_id} -> 200 OK")

    # Step 3: Generate Itinerary
    r = client.post(f'/planner/generate/{trip_id}', follow_redirects=True)
    assert r.status_code == 200
    assert b"Chronological Day Schedule" in r.data
    assert b"Interactive Route Map" in r.data
    print(f"  [OK] Step 3: POST /planner/generate/{trip_id} -> 200 OK (Timeline Rendered)")

    # 5. Test Export Functionality
    print("\n[5/7] Testing Itinerary Export Engines...")
    r = client.get(f'/itinerary/{trip_id}/json')
    assert r.status_code == 200
    json_export = json.loads(r.data)
    assert 'trip' in json_export and 'itinerary' in json_export
    print("  [OK] GET /itinerary/<id>/json -> 200 OK (Valid JSON Payload)")

    r = client.get(f'/itinerary/{trip_id}/pdf')
    assert r.status_code == 200
    assert r.headers['Content-Type'] == 'application/pdf'
    assert len(r.data) > 1000
    print(f"  [OK] GET /itinerary/<id>/pdf -> 200 OK (Generated {len(r.data)} bytes ReportLab PDF)")

    # 6. Test User Feedback Submission
    print("\n[6/7] Testing Feedback Engine...")
    r = client.post(f'/planner/itinerary/{trip_id}/feedback', data={
        'rating': 5,
        'comments': 'Super accurate nature and adventure recommendations for Mahabaleshwar!'
    }, follow_redirects=True)
    assert r.status_code == 200
    print("  [OK] POST /planner/itinerary/<id>/feedback -> 200 OK (5-Star Rating Logged)")

    # 7. Test Admin Dashboard with Admin Login
    print("\n[7/7] Testing Admin Control Panel...")
    with client:
        r = client.post('/auth/login', data={
            'email': 'admin@maharashtra.ai',
            'password': 'Admin@12345'
        }, follow_redirects=True)
        assert r.status_code == 200
        
        r = client.get('/admin/')
        assert r.status_code == 200
        assert b"Control Panel & Analytics" in r.data
        print("  [OK] GET /admin/ -> 200 OK (Admin Dashboard Verified)")

        r = client.get('/admin/attractions')
        assert r.status_code == 200
        assert b"Manage Attractions" in r.data
        print("  [OK] GET /admin/attractions -> 200 OK (CRUD List Verified)")

    print("\n==================================================================")
    print("ALL 7 SYSTEM MODULE TESTS PASSED WITH 100% SUCCESS!")
    print("==================================================================")

if __name__ == '__main__':
    run_tests()
