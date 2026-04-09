# routes/auth_routes.py
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_bcrypt import Bcrypt
from flask_login import login_user, logout_user, login_required
from models.user_model import User
from database.db import users_collection

auth = Blueprint('auth', __name__)
bcrypt = Bcrypt()

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email').strip().lower()
        password = request.form.get('password')
        user_data = User.find_by_email(email)
        if user_data and bcrypt.check_password_hash(user_data['password'], password):
            if not user_data.get('is_active', True):
                flash('Your account has been deactivated.', 'danger')
                return redirect(url_for('auth.login'))
            user = User(user_data)
            login_user(user)
            if user.role == 'admin':
                return redirect(url_for('admin.dashboard'))
            return redirect(url_for('moderator.dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('public.index'))