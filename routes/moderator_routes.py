# routes/moderator_routes.py
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from utils.decorators import moderator_required
from models.post_model import create_post, get_posts_by_author, CATEGORIES
import os, uuid
from werkzeug.utils import secure_filename

moderator = Blueprint('moderator', __name__, url_prefix='/moderator')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'png', 'jpg', 'jpeg', 'gif', 'webp'}

@moderator.route('/dashboard')
@login_required
@moderator_required
def dashboard():
    posts = get_posts_by_author(current_user.id)
    return render_template('dashboard_moderator.html', posts=posts)

@moderator.route('/create-post', methods=['GET', 'POST'])
@login_required
@moderator_required
def create():
    if request.method == 'POST':
        title    = request.form.get('title', '').strip()
        content  = request.form.get('content', '').strip()
        category = request.form.get('category', '')

        # Handle multiple images
        image_filenames = []
        files = request.files.getlist('images')
        for file in files:
            if file and file.filename and allowed_file(file.filename):
                ext = file.filename.rsplit('.', 1)[1].lower()
                fname = f"{uuid.uuid4().hex}.{ext}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], fname))
                image_filenames.append(fname)

        if not title or not content or not category:
            flash('Title, content and category are required.', 'danger')
        else:
            post = {
                'title': title,
                'content': content,
                'category': category,
                'author_id': str(current_user.id),
                'author_name': current_user.name,
                'status': 'pending',
                'images': image_filenames,
                'image': image_filenames[0] if image_filenames else None,  # backward compat
                'created_at': __import__('datetime').datetime.utcnow(),
                'approved_at': None,
                'views': 0
            }
            from database.db import posts_collection
            posts_collection.insert_one(post)
            flash('Post submitted for admin approval!', 'success')
            return redirect(url_for('moderator.dashboard'))

    return render_template('create_post.html', categories=CATEGORIES)

@moderator.route('/edit-post/<post_id>', methods=['GET', 'POST'])
@login_required
@moderator_required
def edit_post(post_id):
    from models.post_model import get_post_by_id, update_post, resubmit_post, CATEGORIES
    from database.db import posts_collection
    from bson import ObjectId

    post = get_post_by_id(post_id)
    if not post:
        abort(404)

    # Only the author can edit (unless admin)
    if str(post['author_id']) != str(current_user.id) and current_user.role != 'admin':
        abort(403)

    # Can only edit pending or rejected posts (not already approved)
    if post['status'] == 'approved' and current_user.role != 'admin':
        flash('Approved posts cannot be edited. Contact admin.', 'warning')
        return redirect(url_for('moderator.dashboard'))

    if request.method == 'POST':
        title    = request.form.get('title', '').strip()
        content  = request.form.get('content', '').strip()
        category = request.form.get('category', '')
        resubmit = request.form.get('resubmit') == '1'

        # Images to remove
        remove_images = request.form.getlist('remove_images')

        # Delete removed image files from disk
        import os
        for img in remove_images:
            try:
                os.remove(os.path.join(current_app.config['UPLOAD_FOLDER'], img))
            except Exception:
                pass

        # New images uploaded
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

        # If rejected and moderator wants to resubmit
        if resubmit and post['status'] == 'rejected':
            resubmit_post(post_id)
            flash('Post updated and resubmitted for admin approval!', 'success')
        else:
            flash('Post updated successfully!', 'success')

        if current_user.role == 'admin':
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('moderator.dashboard'))

    return render_template('edit_post.html', post=post, categories=CATEGORIES)  