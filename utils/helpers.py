from datetime import datetime
import re

def format_date(date):
    """Format date for display"""
    if isinstance(date, str):
        date = datetime.fromisoformat(date)
    return date.strftime('%B %d, %Y at %I:%M %p')

def truncate_text(text, length=150):
    """Truncate text to specified length"""
    if len(text) <= length:
        return text
    return text[:length].rsplit(' ', 1)[0] + '...'

def slugify(text):
    """Create URL-friendly slug"""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def get_category_color(category):
    """Get Bootstrap color for category badge"""
    colors = {
        'Departmental Activities': 'primary',
        'Alumni Sessions': 'success',
        'Industry Expert Talks': 'info',
        'Workshops / Seminars': 'warning',
        'Collaborative Events': 'danger',
        'Competitions': 'dark',
        'Conferences': 'secondary'
    }
    return colors.get(category, 'light')