from flask import Blueprint, render_template, request, flash, jsonify
from flask_login import login_required, current_user
from .models import Post
from . import db

views = Blueprint('views', __name__)


@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')

        if not title or len(title) < 1:
            flash('Post title is too short', category='error')
        elif not content or len(content) < 1:
            flash('Post content is too short', category='error')
        else:
            new_post = Post(title=title, content=content, user_id=current_user.id)
            db.session.add(new_post)
            db.session.commit()
            flash('Post added!', category='success')

    posts = Post.query.order_by(Post.date.desc()).all()
    return render_template("home.html", user=current_user, posts=posts)

@views.route('/delete-post', methods=['POST'])
@login_required
def delete_post():
    post_data = request.get_json()
    post_id = post_data.get('postId')

    post = Post.query.get(post_id)
    if post and post.user_id == current_user.id:
        db.session.delete(post)
        db.session.commit()
        return jsonify({'success': True})

    return jsonify({'success': False})
