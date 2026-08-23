# -*- coding: utf-8 -*-
"""Test AIML Recommender Engine"""
from flask import Flask
from config import Config
from database.db import db
from ml.recommender import recommender

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    # Test Scenario: Mahabaleshwar (dest 2), 3 days, ₹12,000, 4 travelers (Friends), Nature + Adventure + Photography
    results = recommender.rank_attractions(
        destination_id=2,
        selected_interests=['nature', 'adventure', 'photography'],
        travel_type='Friends',
        budget=12000.0,
        num_days=3,
        num_travelers=4,
        pace='Moderate'
    )
    print(f"Total Recommendations returned: {len(results)}")
    for i, r in enumerate(results[:5], 1):
        print(f"{i}. {r['name']} - {r['match_percentage']}% Match | Subscores: {r['sub_scores']}")
        print(f"   XAI Headline: {r['explanation']['headline']}")
        print(f"   Top Reasons : {r['explanation']['reasons']}")
