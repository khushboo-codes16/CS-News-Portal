# routes/public_routes.py
from flask import Blueprint, render_template, request, abort
from models.post_model import get_approved_posts, get_post_by_id, search_posts, CATEGORIES
from database.db import posts_collection

public = Blueprint('public', __name__)

@public.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    posts, total = get_approved_posts(category=category if category else None, page=page)
    total_pages = (total + 8) // 9
    return render_template('index.html', posts=posts, categories=CATEGORIES,
                           current_category=category, page=page, total_pages=total_pages)

@public.route('/post/<post_id>')
def view_post(post_id):
    post = get_post_by_id(post_id)
    if not post or post['status'] != 'approved':
        abort(404)
    posts_collection.update_one({'_id': post['_id']}, {'$inc': {'views': 1}})
    return render_template('view_post.html', post=post)

@public.route('/search')
def search():
    q = request.args.get('q', '').strip()
    results = search_posts(q) if q else []
    return render_template('search_results.html', results=results, query=q)