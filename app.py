# app.py
from flask import Flask, render_template
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from config import Config
from models.user_model import User
from database.db import users_collection
from routes.auth_routes import auth
from routes.admin_routes import admin
from routes.moderator_routes import moderator
from routes.public_routes import public
from bson import ObjectId
import os

app = Flask(__name__)
app.config.from_object(Config)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'warning'

@login_manager.user_loader
def load_user(user_id):
    user_data = User.find_by_id(user_id)
    return User(user_data) if user_data else None

app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(moderator)
app.register_blueprint(public)

@app.errorhandler(403)
def forbidden(e):
    return render_template('403.html'), 403

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

# Run once to create admin account
def create_admin():
    if not users_collection.find_one({'role': 'admin'}):
        hashed = bcrypt.generate_password_hash('Admin@123').decode('utf-8')
        users_collection.insert_one({
            'name': 'Head of Departmen',
            'email': 'admin@cs.edu',
            'password': hashed,
            'role': 'admin',
            'is_active': True
        })
        print("✅ Admin created: admin@cs.edu / Admin@123")

if __name__ == '__main__':
    with app.app_context():
        create_admin()
    app.run(debug=True)