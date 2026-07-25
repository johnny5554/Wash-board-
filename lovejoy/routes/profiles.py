"""Profile Routes - Browse and discover"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import and_, or_
from datetime import datetime
from app import db
from models import User, Profile, Connection, Match

profiles_bp = Blueprint('profiles', __name__, url_prefix='/api/profiles')


@profiles_bp.route('/discover', methods=['GET'])
@login_required
def discover():
    """Discover opposite sex users"""
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    # Get limit from query params
    limit = request.args.get('limit', default=20, type=int)
    
    # Find opposite sex users
    profiles = Profile.query.filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
        Profile.user.has(is_active=True)
    ).limit(limit).all()
    
    result = []
    for profile in profiles:
        # Check if already connected
        existing_connection = Connection.query.filter_by(
            user_id=current_user.id,
            connected_user_id=profile.user_id
        ).first()
        
        result.append({
            'user_id': profile.user_id,
            'name': profile.name,
            'gender': profile.gender,
            'bio': profile.bio,
            'interests': profile.interests,
            'avatar_url': profile.avatar_url,
            'seeking': profile.seeking,
            'is_online': profile.user.is_online,
            'already_connected': existing_connection is not None,
        })
    
    return jsonify({
        'success': True,
        'profiles': result,
        'count': len(result),
    }), 200


@profiles_bp.route('/<int:user_id>', methods=['GET'])
@login_required
def get_profile(user_id):
    """Get specific user profile"""
    user = User.query.get(user_id)
    
    if not user or not user.is_active:
        return jsonify({'error': 'User not found'}), 404
    
    profile = user.profile
    
    # Check connection status
    connection = Connection.query.filter_by(
        user_id=current_user.id,
        connected_user_id=user_id
    ).first()
    
    return jsonify({
        'user_id': user.id,
        'name': profile.name,
        'gender': profile.gender,
        'bio': profile.bio,
        'interests': profile.interests,
        'seeking': profile.seeking,
        'avatar_url': profile.avatar_url,
        'age': profile.age,
        'location': profile.location,
        'is_online': user.is_online,
        'connection_status': connection.status if connection else None,
        'created_at': profile.created_at.isoformat(),
    }), 200


@profiles_bp.route('/online', methods=['GET'])
@login_required
def get_online_opposite_sex():
    """Get list of online opposite sex users"""
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    online_profiles = Profile.query.filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
        Profile.user.has(is_active=True, is_online=True)
    ).all()
    
    result = []
    for profile in online_profiles:
        result.append({
            'user_id': profile.user_id,
            'name': profile.name,
            'bio': profile.bio[:100],
            'interests': profile.interests[:3],
            'avatar_url': profile.avatar_url,
            'came_online': profile.user.last_seen.isoformat(),
        })
    
    return jsonify({
        'success': True,
        'online_count': len(result),
        'profiles': result,
    }), 200


@profiles_bp.route('/recommendations', methods=['GET'])
@login_required
def get_recommendations():
    """Get AI-powered recommendations based on interests and values"""
    current_profile = current_user.profile
    opposite_gender = 'female' if current_profile.gender == 'male' else 'male'
    
    # Get all opposite sex profiles
    candidates = Profile.query.filter(
        Profile.gender == opposite_gender,
        Profile.user_id != current_user.id,
    ).all()
    
    scored = []
    
    for candidate in candidates:
        # Calculate compatibility score
        score = 0
        current_interests = set(current_profile.interests or [])
        candidate_interests = set(candidate.interests or [])
        
        # Shared interests (40% of score)
        shared = current_interests.intersection(candidate_interests)
        interest_score = (len(shared) / max(len(current_interests), len(candidate_interests), 1)) * 40
        score += interest_score
        
        # Online bonus (30%)
        if candidate.user.is_online:
            score += 30
        
        # Recent activity bonus (20%)
        from datetime import timedelta
        if (datetime.utcnow() - candidate.user.last_seen) < timedelta(hours=1):
            score += 20
        
        # Active profile bonus (10%)
        if candidate.verification_status == 'verified':
            score += 10
        
        scored.append({
            'candidate': candidate,
            'score': min(score, 100),
            'shared_interests': list(shared),
        })
    
    # Sort by score
    scored.sort(key=lambda x: x['score'], reverse=True)
    
    result = []
    for item in scored[:20]:
        candidate = item['candidate']
        result.append({
            'user_id': candidate.user_id,
            'name': candidate.name,
            'bio': candidate.bio,
            'interests': candidate.interests,
            'avatar_url': candidate.avatar_url,
            'is_online': candidate.user.is_online,
            'compatibility_score': item['score'],
            'shared_interests': item['shared_interests'],
        })
    
    return jsonify({
        'success': True,
        'recommendations': result,
        'count': len(result),
    }), 200
