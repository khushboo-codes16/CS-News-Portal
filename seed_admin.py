from app import app
from database.mongodb import mongo, init_db
import bcrypt
from datetime import datetime
import os

def seed_admin():
    """Create admin user if it doesn't exist"""
    with app.app_context():
        try:
            # Initialize database connection
            init_db(app)
            
            # Check if admin exists
            admin = mongo.db.users.find_one({'email': 'admin@csdept.edu.in'})
            
            if not admin:
                # Create admin user
                hashed_password = bcrypt.hashpw('Admin@123'.encode('utf-8'), bcrypt.gensalt())
                
                admin_user = {
                    'name': 'Administrator',
                    'email': 'admin@csdept.edu.in',
                    'password': hashed_password,
                    'role': 'admin',
                    'is_active': True,
                    'created_at': datetime.utcnow(),
                    'last_login': None
                }
                
                result = mongo.db.users.insert_one(admin_user)
                print("=" * 50)
                print("✅ Admin user created successfully!")
                print("=" * 50)
                print(f"📧 Email: admin@csdept.edu.in")
                print(f"🔑 Password: Admin@123")
                print("=" * 50)
                print("⚠️  Please change the password after first login!")
            else:
                print("=" * 50)
                print("ℹ️  Admin user already exists!")
                print("=" * 50)
                print(f"📧 Email: {admin['email']}")
                print(f"👤 Name: {admin['name']}")
                print(f"🎭 Role: {admin['role']}")
                print("=" * 50)
                
        except Exception as e:
            print("=" * 50)
            print("❌ Error seeding admin user:")
            print(f"Error: {e}")
            print("=" * 50)
            print("\n💡 Troubleshooting Tips:")
            print("1. Make sure MongoDB Atlas is running")
            print("2. Check your internet connection")
            print("3. Verify MONGO_URI in .env file")
            print("4. Check if IP address is whitelisted in MongoDB Atlas")
            print("=" * 50)

if __name__ == '__main__':
    seed_admin()