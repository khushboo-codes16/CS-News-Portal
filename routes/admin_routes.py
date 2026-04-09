# routes/admin_routes.py
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from flask_bcrypt import Bcrypt
from utils.decorators import admin_required
from models.post_model import get_pending_posts, update_post_status, get_post_by_id, delete_post, get_approved_posts
from database.db import users_collection, posts_collection
from bson import ObjectId

admin = Blueprint('admin', __name__, url_prefix='/admin')
bcrypt = Bcrypt()

@admin.route('/dashboard')
@login_required
@admin_required
def dashboard():
    pending = get_pending_posts()
    total_posts = posts_collection.count_documents({})
    total_users = users_collection.count_documents({})
    approved = posts_collection.count_documents({'status': 'approved'})
    return render_template('dashboard_admin.html',
                           pending_posts=pending,
                           total_posts=total_posts,
                           total_users=total_users,
                           approved_count=approved)

# Add this to routes/admin_routes.py

@admin.route('/preview/<post_id>')
@login_required
@admin_required
def preview_post(post_id):
    from models.post_model import get_post_by_id
    post = get_post_by_id(post_id)
    if not post:
        abort(404)
    return render_template('preview_post.html', post=post)

@admin.route('/approve/<post_id>')
@login_required
@admin_required
def approve_post(post_id):
    update_post_status(post_id, 'approved')
    flash('Post approved and published!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin.route('/reject/<post_id>')
@login_required
@admin_required
def reject_post(post_id):
    update_post_status(post_id, 'rejected')
    flash('Post has been rejected.', 'warning')
    return redirect(url_for('admin.dashboard'))

@admin.route('/delete/<post_id>')
@login_required
@admin_required
def delete(post_id):
    delete_post(post_id)
    flash('Post deleted.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin.route('/create-moderator', methods=['GET', 'POST'])
@login_required
@admin_required
def create_moderator():
    if request.method == 'POST':
        name = request.form.get('name').strip()
        email = request.form.get('email').strip().lower()
        password = request.form.get('password')
        if users_collection.find_one({'email': email}):
            flash('Email already registered.', 'danger')
        else:
            hashed = bcrypt.generate_password_hash(password).decode('utf-8')
            users_collection.insert_one({
                'name': name, 'email': email,
                'password': hashed, 'role': 'moderator', 'is_active': True
            })
            flash(f'Moderator {name} created successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    return render_template('create_moderator.html')

@admin.route('/all-posts')
@login_required
@admin_required
def all_posts():
    posts = list(posts_collection.find().sort('created_at', -1))
    return render_template('all_posts.html', posts=posts)

@admin.route('/edit-post/<post_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_post(post_id):
    from models.post_model import get_post_by_id, update_post, CATEGORIES
    import os, uuid
    from werkzeug.utils import secure_filename

    post = get_post_by_id(post_id)
    if not post:
        abort(404)

    def allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png','jpg','jpeg','gif','webp'}

    if request.method == 'POST':
        title    = request.form.get('title', '').strip()
        content  = request.form.get('content', '').strip()
        category = request.form.get('category', '')

        remove_images = request.form.getlist('remove_images')
        for img in remove_images:
            try:
                os.remove(os.path.join(current_app.config['UPLOAD_FOLDER'], img))
            except Exception:
                pass

        new_images = []
        files = request.files.getlist('new_images')
        for file in files:
            if file and file.filename and allowed_file(file.filename):
                ext = file.filename.rsplit('.', 1)[1].lower()
                fname = f"{uuid.uuid4().hex}.{ext}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], fname))
                new_images.append(fname)

        if not title or not content or not category:
            flash('All fields are required.', 'danger')
            return render_template('edit_post.html', post=post, categories=CATEGORIES)

        update_post(post_id, title, content, category, new_images, remove_images)
        flash('Post updated successfully!', 'success')
        return redirect(url_for('admin.preview_post', post_id=post_id))
    return render_template('edit_post.html', post=post, categories=CATEGORIES)