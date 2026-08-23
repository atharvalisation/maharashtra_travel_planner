# -*- coding: utf-8 -*-
"""
Main Application Entry Point for Maharashtra Smart AI Travel Itinerary Planner.
"""
import os
from flask import Flask, render_template
from flask_login import LoginManager
from flask_cors import CORS
from config import Config
from database.db import db
from models import User, Destination
from routes import auth_bp, public_bp, planner_bp, api_bp, admin_bp, export_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    CORS(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Global context processor
    @app.context_processor
    def inject_global_data():
        try:
            nav_destinations = Destination.query.all()
        except Exception:
            nav_destinations = []
        return dict(
            nav_destinations=nav_destinations,
            app_name="Maharashtra Smart AI Travel Planner"
        )

    # Register Blueprints
    app.register_blueprint(public_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(planner_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(export_bp)

    # Error Handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('500.html'), 500

    return app

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("Starting Maharashtra Smart AI Travel Planner...")
    print("Open your browser at http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
