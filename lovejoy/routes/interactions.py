"""Interaction Routes - Flirts, kisses, messages"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime
from app import db, socketio
from models import User, Interaction, Connection

interactions_bp = Blueprint('interactions', __name__, url_prefix='/api/interactions')


@interactions_bp.route('/flirt', methods=['POST'])
@login_required
def send_flirt():
    """Send a flirt to another user"""
    data = request.get_json()
    to_user_id = data.get('to_user_id')
    message = data.get('message', '')
    
    if not to_user_id:
        return jsonify({'error': 'Missing to_user_id'}), 400
    
    to_user = User.query.get(to_user_id)
    if not to_user:
        return jsonify({'error': 'User not found'}), 404
    
    # Check if same gender
    if current_user.profile.gender == to_user.profile.gender:
        return jsonify({'error': 'Flirts are for opposite sex connections'}), 400
    
    # Create interaction
    interaction = Interaction(
        from_user_id=current_user.id,
        to_user_id=to_user_id,
        interaction_type='flirt',
        message=message,
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    # Update or create connection
    connection = Connection.query.filter_by(
        user_id=current_user.id,
        connected_user_id=to_user_id
    ).first()
    
    if not connection:
        connection = Connection(
            user_id=current_user.id,
            connected_user_id=to_user_id,
            status='spark',
        )
        db.session.add(connection)
    
    connection.total_interactions += 1
    connection.last_interaction_at = datetime.utcnow()
    db.session.commit()
    
    # Emit via WebSocket
    socketio.emit('flirt_received', {
        'from_user_id': current_user.id,
        'from_name': current_user.profile.name,
        'message': message,
        'emoji': '💝',
        'timestamp': datetime.utcnow().isoformat(),
    }, room=f'user_{to_user_id}')
    
    return jsonify({
        'success': True,
        'message': '💝 Your flirt was sent with love',
        'interaction_id': interaction.id,
    }), 201


@interactions_bp.route('/kiss', methods=['POST'])
@login_required
def send_kiss():
    """Send a kiss (affection) to another user"""
    data = request.get_json()
    to_user_id = data.get('to_user_id')
    
    if not to_user_id:
        return jsonify({'error': 'Missing to_user_id'}), 400
    
    to_user = User.query.get(to_user_id)
    if not to_user:
        return jsonify({'error': 'User not found'}), 404
    
    # Check if same gender
    if current_user.profile.gender == to_user.profile.gender:
        return jsonify({'error': 'Kisses are for opposite sex connections'}), 400
    
    # Create interaction
    interaction = Interaction(
        from_user_id=current_user.id,
        to_user_id=to_user_id,
        interaction_type='kiss',
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    # Update connection
    connection = Connection.query.filter_by(
        user_id=current_user.id,
        connected_user_id=to_user_id
    ).first()
    
    if connection:
        connection.total_interactions += 1
        connection.last_interaction_at = datetime.utcnow()
        db.session.commit()
    
    kiss_emojis = ['😘', '💋', '🥰', '✨', '❤️']
    import random
    chosen_emoji = random.choice(kiss_emojis)
    
    # Emit via WebSocket
    socketio.emit('kiss_received', {
        'from_user_id': current_user.id,
        'from_name': current_user.profile.name,
        'emoji': chosen_emoji,
        'timestamp': datetime.utcnow().isoformat(),
    }, room=f'user_{to_user_id}')
    
    return jsonify({
        'success': True,
        'message': f'{chosen_emoji} Kiss sent!',
        'interaction_id': interaction.id,
    }), 201


@interactions_bp.route('/received', methods=['GET'])
@login_required
def get_received_interactions():
    """Get all interactions received by current user"""
    interactions = Interaction.query.filter_by(
        to_user_id=current_user.id
    ).order_by(Interaction.created_at.desc()).all()
    
    result = []
    for interaction in interactions:
        sender = User.query.get(interaction.from_user_id)
        result.append({
            'interaction_id': interaction.id,
            'from_user_id': interaction.from_user_id,
            'from_name': sender.profile.name,
            'from_avatar': sender.profile.avatar_url,
            'type': interaction.interaction_type,
            'message': interaction.message,
            'is_read': interaction.is_read,
            'created_at': interaction.created_at.isoformat(),
        })
    
    return jsonify({
        'success': True,
        'interactions': result,
        'count': len(result),
    }), 200


@interactions_bp.route('/<int:interaction_id>/read', methods=['PUT'])
@login_required
def mark_as_read(interaction_id):
    """Mark interaction as read"""
    interaction = Interaction.query.get(interaction_id)
    
    if not interaction or interaction.to_user_id != current_user.id:
        return jsonify({'error': 'Not found'}), 404
    
    interaction.is_read = True
    db.session.commit()
    
    return jsonify({'success': True}), 200


@interactions_bp.route('/stats', methods=['GET'])
@login_required
def get_interaction_stats():
    """Get interaction statistics"""
    flirts_sent = Interaction.query.filter_by(
        from_user_id=current_user.id,
        interaction_type='flirt'
    ).count()
    
    flirts_received = Interaction.query.filter_by(
        to_user_id=current_user.id,
        interaction_type='flirt'
    ).count()
    
    kisses_sent = Interaction.query.filter_by(
        from_user_id=current_user.id,
        interaction_type='kiss'
    ).count()
    
    kisses_received = Interaction.query.filter_by(
        to_user_id=current_user.id,
        interaction_type='kiss'
    ).count()
    
    connections = Connection.query.filter_by(
        user_id=current_user.id
    ).all()
    
    return jsonify({
        'success': True,
        'stats': {
            'flirts_sent': flirts_sent,
            'flirts_received': flirts_received,
            'kisses_sent': kisses_sent,
            'kisses_received': kisses_received,
            'total_connections': len(connections),
            'spark_connections': sum(1 for c in connections if c.status == 'spark'),
            'flame_connections': sum(1 for c in connections if c.status == 'flame'),
            'bonfire_connections': sum(1 for c in connections if c.status == 'bonfire'),
            'eternal_connections': sum(1 for c in connections if c.status == 'eternal'),
        }
    }), 200
