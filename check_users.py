from app import app
from database.mongodb import mongo, init_db

with app.app_context():
    init_db(app)
    
    # Count users
    user_count = mongo.db.users.count_documents({})
    print(f"Total users: {user_count}")
    
    # List all users
    users = mongo.db.users.find({})
    print("\nUsers in database:")
    for user in users:
        print(f"- {user['name']} ({user['email']}) - Role: {user['role']} - Active: {user.get('is_active', True)}")
    
    # Check if admin exists
    admin = mongo.db.users.find_one({'email': 'admin@csdept.edu.in'})
    if admin:
        print("\n✅ Admin user exists!")
        print(f"   Name: {admin['name']}")
        print(f"   Email: {admin['email']}")
        print(f"   Role: {admin['role']}")
    else:
        print("\n⚠️ Admin user not found!")