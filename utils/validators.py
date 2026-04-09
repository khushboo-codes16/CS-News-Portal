import re

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    if not re.search(r'[0-9]', password):
        return False, "Password must contain at least one number"
    return True, "Password is valid"

def validate_post_data(data):
    """Validate post data"""
    errors = []
    
    if not data.get('title') or len(data['title']) < 5:
        errors.append("Title must be at least 5 characters")
    
    if not data.get('content') or len(data['content']) < 20:
        errors.append("Content must be at least 20 characters")
    
    if not data.get('category'):
        errors.append("Please select a category")
    
    return errors