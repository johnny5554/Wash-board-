"""Database Models for LoveJoy

Handles:
- User accounts
- Profiles (male/female)
- Interactions (flirts, kisses, messages)
- Connections and relationships
- Affirmations and messages
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User account model"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    is_online = db.Column(db.Boolean, default=False)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = db.relationship('Profile', uselist=False, backref='user', cascade='all, delete-orphan')
    sent_interactions = db.relationship(
        'Interaction',
        foreign_keys='Interaction.from_user_id',
        backref='sender',
        cascade='all, delete-orphan'
    )
    received_interactions = db.relationship(
        'Interaction',
        foreign_keys='Interaction.to_user_id',
        backref='recipient',
        cascade='all, delete-orphan'
    )
    connections = db.relationship('Connection', backref='user', cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.email}>'


class Profile(db.Model):
    """User profile (male or female specific)"""
    __tablename__ = 'profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    name = db.Column(db.String(120), nullable=False)
    bio = db.Column(db.Text)
    gender = db.Column(db.String(20), nullable=False)  # 'male', 'female', 'non-binary'
    age = db.Column(db.Integer)
    location = db.Column(db.String(255))
    avatar_url = db.Column(db.String(500))
    interests = db.Column(db.JSON)  # Array of interests
    seeking = db.Column(db.Text)  # What they're looking for
    looking_for = db.Column(db.JSON)  # Detailed preferences
    verification_status = db.Column(db.String(20), default='unverified')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Profile {self.name} ({self.gender})>'


class Interaction(db.Model):
    """Interaction between two users (flirts, kisses, messages)"""
    __tablename__ = 'interactions'
    
    id = db.Column(db.Integer, primary_key=True)
    from_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    to_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    interaction_type = db.Column(db.String(50), nullable=False)  # 'flirt', 'kiss', 'message', 'vibe_check'
    message = db.Column(db.Text)  # For flirts and messages
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    responded_at = db.Column(db.DateTime)
    response_type = db.Column(db.String(50))  # 'kiss_back', 'flirt_back', 'block', etc.
    
    def __repr__(self):
        return f'<Interaction {self.interaction_type} from {self.from_user_id} to {self.to_user_id}>'


class Connection(db.Model):
    """Connection/relationship between two users"""
    __tablename__ = 'connections'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    connected_user_id = db.Column(db.Integer, nullable=False, index=True)
    status = db.Column(db.String(50), default='spark')  # spark, flame, bonfire, eternal
    compatibility_score = db.Column(db.Float, default=0.0)  # 0-100
    total_interactions = db.Column(db.Integer, default=0)
    last_interaction_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_mutual = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f'<Connection {self.user_id} -> {self.connected_user_id} ({self.status})>'


class Affirmation(db.Model):
    """Daily affirmations sent to users"""
    __tablename__ = 'affirmations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    gender = db.Column(db.String(20))  # Which gender it was for
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Affirmation for user {self.user_id}>'


class Match(db.Model):
    """Potential matches based on compatibility algorithm"""
    __tablename__ = 'matches'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    matched_user_id = db.Column(db.Integer, nullable=False, index=True)
    compatibility_score = db.Column(db.Float)  # 0-100
    shared_interests = db.Column(db.JSON)  # Array of common interests
    reason = db.Column(db.Text)  # Why they were matched
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_viewed = db.Column(db.Boolean, default=False)
    is_liked = db.Column(db.Boolean, default=False)
    is_passed = db.Column(db.Boolean, default=False)
    
    def __repr__(self):
        return f'<Match {self.user_id} -> {self.matched_user_id}>'
