# models/post_model.py
from database.db import posts_collection
from bson import ObjectId
from datetime import datetime

CATEGORIES = [
    'Departmental Activities',
    'Alumni Sessions',
    'Industry Expert Talks',
    'Workshops / Seminars',
    'Collaborative Events',
    'Competitions',
    'Conferences'
]

def create_post(title, content, category, author_id, author_name, image_filename=None):
    post = {
        'title': title,
        'content': content,
        'category': category,
        'author_id': str(author_id),
        'author_name': author_name,
        'status': 'pending',
        'image': image_filename,
        'created_at': datetime.utcnow(),
        'approved_at': None,
        'views': 0
    }
    result = posts_collection.insert_one(post)
    return result.inserted_id

def get_approved_posts(category=None, page=1, per_page=9):
    query = {'status': 'approved'}
    if category:
        query['category'] = category
    skip = (page - 1) * per_page
    posts = list(posts_collection.find(query).sort('approved_at', -1).skip(skip).limit(per_page))
    total = posts_collection.count_documents(query)
    return posts, total

def get_pending_posts():
    return list(posts_collection.find({'status': 'pending'}).sort('created_at', -1))

def get_posts_by_author(author_id):
    return list(posts_collection.find({'author_id': str(author_id)}).sort('created_at', -1))

def update_post_status(post_id, status):
    update_data = {'status': status}
    if status == 'approved':
        update_data['approved_at'] = datetime.utcnow()
    posts_collection.update_one({'_id': ObjectId(post_id)}, {'$set': update_data})

def get_post_by_id(post_id):
    return posts_collection.find_one({'_id': ObjectId(post_id)})

def delete_post(post_id):
    posts_collection.delete_one({'_id': ObjectId(post_id)})

def search_posts(query_text):
    return list(posts_collection.find({
        'status': 'approved',
        '$or': [
            {'title': {'$regex': query_text, '$options': 'i'}},
            {'content': {'$regex': query_text, '$options': 'i'}},
            {'category': {'$regex': query_text, '$options': 'i'}}
        ]
    }))

def update_post(post_id, title, content, category, new_images=None, remove_images=None):
    from datetime import datetime
    post = get_post_by_id(post_id)
    if not post:
        return False

    update_data = {
        'title': title,
        'content': content,
        'category': category,
        'edited_at': datetime.utcnow()
    }

    # Handle image updates
    current_images = post.get('images', [])
    if remove_images:
        current_images = [img for img in current_images if img not in remove_images]
    if new_images:
        current_images = current_images + new_images

    update_data['images'] = current_images
    update_data['image'] = current_images[0] if current_images else None

    posts_collection.update_one(
        {'_id': ObjectId(post_id)},
        {'$set': update_data}
    )
    return True


def resubmit_post(post_id):
    from datetime import datetime
    posts_collection.update_one(
        {'_id': ObjectId(post_id)},
        {'$set': {
            'status': 'pending',
            'resubmitted_at': datetime.utcnow(),
            'approved_at': None
        }}
    )