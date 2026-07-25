"""LoveJoy Web Application - Beautiful, Subtle Interface

Built with Flask and modern UI principles:
- Responsive design
- Real-time WebSocket updates
- Subtle animations and transitions
- Mobile-first approach
"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from flask_socketio import SocketIO, emit, join_room, leave_room
import os
from dotenv import load_dotenv
from datetime import datetime
import json

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'lovejoy-secret-key-2024')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL',
    'postgresql://localhost/lovejoy_db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
socketio = SocketIO(app, cors_allowed_origins="*")

CORS(app)

# Import models and routes
from models import User, Profile, Interaction, Connection
from routes.auth import auth_bp
from routes.profiles import profiles_bp
from routes.interactions import interactions_bp
from routes.search import search_bp

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(profiles_bp)
app.register_blueprint(interactions_bp)
app.register_blueprint(search_bp)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route('/')
def index():
    """Home page"""
    if current_user.is_authenticated:
        return render_template('dashboard.html')
    return render_template('index.html')


@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'alive',
        'message': 'LoveJoy engine is beating ❤️',
        'timestamp': datetime.now().isoformat(),
    })


# WebSocket Events
@socketio.on('connect')
def handle_connect():
    """User connects to WebSocket"""
    if current_user.is_authenticated:
        user_id = current_user.id
        join_room(f'user_{user_id}')
        join_room(f'gender_{current_user.profile.gender}')
        
        emit('connection_status', {
            'status': 'connected',
            'message': f'Welcome back, {current_user.profile.name}! 💝',
            'timestamp': datetime.now().isoformat(),
        })
        
        # Broadcast to opposite sex that someone came online
        opposite_gender = 'female' if current_user.profile.gender == 'male' else 'male'
        socketio.emit('opposite_sex_online', {
            'user_id': user_id,
            'name': current_user.profile.name,
            'bio': current_user.profile.bio,
            'came_online': datetime.now().isoformat(),
        }, room=f'gender_{opposite_gender}')


@socketio.on('disconnect')
def handle_disconnect():
    """User disconnects"""
    if current_user.is_authenticated:
        user_id = current_user.id
        leave_room(f'user_{user_id}')
        leave_room(f'gender_{current_user.profile.gender}')


@socketio.on('send_flirt')
def handle_flirt(data):
    """Handle flirt interaction"""
    if not current_user.is_authenticated:
        return False
    
    to_user_id = data.get('to_user_id')
    message = data.get('message', '')
    
    # Create interaction
    interaction = Interaction(
        from_user_id=current_user.id,
        to_user_id=to_user_id,
        interaction_type='flirt',
        message=message,
        created_at=datetime.now(),
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    # Emit to recipient
    socketio.emit('flirt_received', {
        'from_user_id': current_user.id,
        'from_name': current_user.profile.name,
        'message': message,
        'emoji': '💝',
        'timestamp': datetime.now().isoformat(),
    }, room=f'user_{to_user_id}')
    
    return True


@socketio.on('send_kiss')
def handle_kiss(data):
    """Handle kiss interaction"""
    if not current_user.is_authenticated:
        return False
    
    to_user_id = data.get('to_user_id')
    
    # Create interaction
    interaction = Interaction(
        from_user_id=current_user.id,
        to_user_id=to_user_id,
        interaction_type='kiss',
        created_at=datetime.now(),
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    kiss_emojis = ['😘', '💋', '🥰', '✨', '❤️']
    import random
    
    # Emit to recipient
    socketio.emit('kiss_received', {
        'from_user_id': current_user.id,
        'from_name': current_user.profile.name,
        'emoji': random.choice(kiss_emojis),
        'timestamp': datetime.now().isoformat(),
    }, room=f'user_{to_user_id}')
    
    return True


@socketio.on('get_daily_affirmation')
def handle_affirmation():
    """Send daily affirmation"""
    if not current_user.is_authenticated:
        return False
    
    affirmations_male = [
        "Your strength is not in avoiding vulnerability—it's in embracing it. Someone amazing will see that.",
        "You code solutions. You'll code a beautiful love story too.",
        "Real love knows no algorithm. Your authentic self is enough.",
        "Every hardship you've coded through has made your heart stronger.",
        "She's looking for exactly what you have to offer—yourself.",
        "Your passion for building things? That's attractive. Keep it.",
        "Love doesn't judge your code. It celebrates your courage.",
        "Today, one person might think you're exactly what they've been looking for.",
    ]
    
    affirmations_female = [
        "Never dim your light for someone who can't handle your brilliance.",
        "Your ambition is attractive. Don't apologize for it.",
        "Real love respects your hustle and your heart.",
        "Someone is looking for exactly your kind of magic.",
        "Your value is not determined by relationship status. Own that.",
        "Confidence looks good on you. Wear it proudly.",
        "Today, someone might realize why they've been waiting.",
        "Your intelligence deserves intelligence back.",
    ]
    
    import random
    affirmations = affirmations_female if current_user.profile.gender == 'female' else affirmations_male
    
    emit('daily_affirmation', {
        'message': random.choice(affirmations),
        'timestamp': datetime.now().isoformat(),
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("" * 15 + "🌸 LOVEJOY WEB APPLICATION 🌸")
    print("="*60)
    print("\nStarting LoveJoy web server...")
    print("In the name of love, we code.")
    print("\nAvailable at: http://localhost:5000")
    print("WebSocket at: ws://localhost:5000")
    print("\n" + "="*60 + "\n")
    
    with app.app_context():
        db.create_all()
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
