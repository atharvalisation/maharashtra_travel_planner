# -*- coding: utf-8 -*-
"""
Authentication and User Account Routes.
Handles user registration, login, logout, and preference management.
"""
from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from database.db import db
from models import User, UserPreference

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('public.index'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        remember = bool(request.form.get('remember'))

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f"Welcome back, {user.username}!", "success")
            next_page = request.args.get('next')
            return redirect(next_page or url_for('public.index'))
        else:
            flash("Invalid email or password. Please try again.", "danger")

    return render_template('auth/login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('public.index'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()

        if password != confirm_password:
            flash("Passwords do not match.", "warning")
            return render_template('auth/register.html')

        if User.query.filter_by(email=email).first():
            flash("An account with this email already exists.", "warning")
            return render_template('auth/register.html')

        if User.query.filter_by(username=username).first():
            flash("Username already taken. Please choose another.", "warning")
            return render_template('auth/register.html')

        user = User(username=username, email=email, role='user')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # Create default preference vector
        pref = UserPreference(
            user_id=user.user_id,
            nature=float(request.form.get('pref_nature', 0.5)),
            adventure=float(request.form.get('pref_adventure', 0.5)),
            history=float(request.form.get('pref_history', 0.5)),
            religious=float(request.form.get('pref_religious', 0.5)),
            beach=float(request.form.get('pref_beach', 0.5)),
            wildlife=float(request.form.get('pref_wildlife', 0.5)),
            food=float(request.form.get('pref_food', 0.5)),
            shopping=float(request.form.get('pref_shopping', 0.5)),
            photography=float(request.form.get('pref_photography', 0.5)),
            relaxation=float(request.form.get('pref_relaxation', 0.5)),
            family=float(request.form.get('pref_family', 0.5))
        )
        db.session.add(pref)
        db.session.commit()

        login_user(user)
        flash("Account created successfully! Welcome to Maharashtra AI Travel Planner.", "success")
        return redirect(url_for('public.index'))

    return render_template('auth/register.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for('public.index'))

@auth_bp.route('/preferences', methods=['POST'])
@login_required
def update_preferences():
    pref = current_user.preferences
    if not pref:
        pref = UserPreference(user_id=current_user.user_id)
        db.session.add(pref)

    for field in ['nature', 'adventure', 'history', 'religious', 'beach', 'wildlife',
                  'food', 'shopping', 'photography', 'relaxation', 'family']:
        val = request.form.get(f'pref_{field}')
        if val is not None:
            setattr(pref, field, float(val))

    db.session.commit()
    flash("Your travel preferences have been updated!", "success")
    return redirect(request.referrer or url_for('public.index'))
