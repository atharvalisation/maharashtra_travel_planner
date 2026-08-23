# -*- coding: utf-8 -*-
"""
Standalone Database Setup & Seeding Script.
Run this script directly from terminal: python seed_database.py
"""
import sys
from flask import Flask
from config import Config
from database.db import db
from database.seed_data import seed_all

def init_and_seed():
    print("==================================================================")
    print("Maharashtra Smart AI Travel Planner - Database Setup & Seeding")
    print("==================================================================")
    
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        print(f"Connecting to database: {app.config['SQLALCHEMY_DATABASE_URI']}")
        print("Creating all database tables...")
        db.create_all()
        print("Tables created successfully!")
        
        print("\nPopulating authoritative data from JSON dataset...")
        seed_all(app)
        
        print("\n==================================================================")
        print("Database initialized and seeded successfully!")
        print("Admin Credentials : admin@maharashtra.ai / Admin@12345")
        print("Demo User         : traveler@example.com / Traveler@123")
        print("==================================================================")

if __name__ == '__main__':
    init_and_seed()
