"""Authentication Routes"""

from flask import Blueprint, request, jsonify, render_template
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.security import generate_password_hash
from datetime import datetime
from app import db
from models import User, Profile

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 409
    
    # Create user
    user = User(email=data['email'])
    user.set_password(data['password'])
    db.session.add(user)
    db.session.flush()
    
    # Create profile
    profile = Profile(
        user_id=user.id,
        name=data.get('name', 'User'),
        gender=data.get('gender', 'non-binary'),
        bio=data.get('bio', ''),
        interests=data.get('interests', []),
        seeking=data.get('seeking', ''),
    )
    db.session.add(profile)
    db.session.commit()
    
    login_user(user)
    
    return jsonify({
        'success': True,
        'message': '💝 Welcome to LoveJoy!',
        'user_id': user.id,
        'profile': {
            'name': profile.name,
            'gender': profile.gender,
        }
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Missing email or password'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Invalid credentials'}), 401
    
    login_user(user)
    user.is_online = True
    user.last_seen = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Welcome back, {user.profile.name}!',
        'user_id': user.id,
    }), 200


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """Logout user"""
    current_user.is_online = False
    db.session.commit()
    logout_user()
    return jsonify({'success': True, 'message': 'See you soon!'}), 200


@auth_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """Get current user profile"""
    profile = current_user.profile
    return jsonify({
        'user_id': current_user.id,
        'email': current_user.email,
        'name': profile.name,
        'gender': profile.gender,
        'bio': profile.bio,
        'interests': profile.interests,
        'seeking': profile.seeking,
        'is_online': current_user.is_online,
    }), 200


@auth_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """Update user profile"""
    data = request.get_json()
    profile = current_user.profile
    
    if 'name' in data:
        profile.name = data['name']
    if 'bio' in data:
        profile.bio = data['bio']
    if 'interests' in data:
        profile.interests = data['interests']
    if 'seeking' in data:
        profile.seeking = data['seeking']
    if 'avatar_url' in data:
        profile.avatar_url = data['avatar_url']
    
    profile.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Profile updated',
        'profile': {
            'name': profile.name,
            'bio': profile.bio,
            'interests': profile.interests,
        }
    }), 200
