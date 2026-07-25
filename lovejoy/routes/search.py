"""Search and Discovery Routes"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import and_, or_
from app import db
from models import Profile

search_bp = Blueprint('search', __name__, url_prefix='/api/search')


@search_bp.route('/by-interest', methods=['GET'])
@login_required
def search_by_interest():
    """Search users by shared interests"""
    interest = request.args.get('interest')
    
    if not interest:
        return jsonify({'error': 'Missing interest parameter'}), 400
    
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    # Search for profiles with interest
    profiles = db.session.query(Profile).filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
        Profile.interests.contains([interest])
    ).all()
    
    result = []
    for profile in profiles:
        result.append({
            'user_id': profile.user_id,
            'name': profile.name,
            'bio': profile.bio,
            'interests': profile.interests,
            'avatar_url': profile.avatar_url,
            'is_online': profile.user.is_online,
        })
    
    return jsonify({
        'success': True,
        'search_term': interest,
        'results': result,
        'count': len(result),
    }), 200


@search_bp.route('/by-name', methods=['GET'])
@login_required
def search_by_name():
    """Search users by name"""
    name = request.args.get('name')
    
    if not name:
        return jsonify({'error': 'Missing name parameter'}), 400
    
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    # Search for profiles
    profiles = Profile.query.filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
        Profile.name.ilike(f'%{name}%')
    ).limit(20).all()
    
    result = []
    for profile in profiles:
        result.append({
            'user_id': profile.user_id,
            'name': profile.name,
            'bio': profile.bio[:100],
            'avatar_url': profile.avatar_url,
            'is_online': profile.user.is_online,
        })
    
    return jsonify({
        'success': True,
        'search_term': name,
        'results': result,
        'count': len(result),
    }), 200


@search_bp.route('/nearby', methods=['GET'])
@login_required
def search_nearby():
    """Search users by location (nearby)"""
    location = request.args.get('location')
    
    if not location:
        return jsonify({'error': 'Missing location parameter'}), 400
    
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    # Search for profiles in same location
    profiles = Profile.query.filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
        Profile.location == location
    ).limit(20).all()
    
    result = []
    for profile in profiles:
        result.append({
            'user_id': profile.user_id,
            'name': profile.name,
            'bio': profile.bio,
            'interests': profile.interests,
            'avatar_url': profile.avatar_url,
            'location': profile.location,
            'is_online': profile.user.is_online,
        })
    
    return jsonify({
        'success': True,
        'search_term': location,
        'results': result,
        'count': len(result),
    }), 200
