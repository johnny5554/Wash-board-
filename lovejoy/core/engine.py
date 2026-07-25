"""LoveJoy Engine - The heart of the platform

Responsible for:
- Managing profiles (male, female, non-binary)
- Detecting opposite sex presence
- Processing connections and interactions
- Generating daily inspiration
- Orchestrating the complete love journey
"""

import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from enum import Enum


class ConnectionState(Enum):
    """Stages of romantic connection"""
    DORMANT = "dormant"          # No connection yet
    SPARK = "spark"              # Initial attraction
    FLAME = "flame"              # Growing mutual interest
    BONFIRE = "bonfire"          # Strong connection developing
    ETERNAL = "eternal"          # Deep, meaningful relationship


class InteractionType(Enum):
    """Types of romantic interactions"""
    FLIRT = "flirt"
    KISS = "kiss"
    LOVE_NOTE = "love_note"
    VIBE_CHECK = "vibe_check"
    CURIOSITY = "curiosity"


class LoveJoyEngine:
    """The core engine that powers LoveJoy connections"""

    def __init__(self):
        self.profiles: Dict[str, any] = {}
        self.connections: List[Tuple[str, str]] = []
        self.interactions: Dict[str, List] = {}
        self.online_users: Dict[str, str] = {}  # user_id -> gender
        self.daily_affirmations: Dict[str, str] = {}
        
    def register_profile(self, profile_data: dict) -> bool:
        """Register a new user profile"""
        user_id = profile_data.get('id')
        gender = profile_data.get('gender')
        
        if not user_id or not gender:
            return False
        
        self.profiles[user_id] = {
            'data': profile_data,
            'created_at': datetime.now(),
            'status': 'active',
            'interactions_count': 0,
            'connections_count': 0,
        }
        
        return True
    
    def user_comes_online(self, user_id: str, gender: str) -> Dict:
        """Called when a user comes online"""
        self.online_users[user_id] = gender
        
        # Find opposite sex members online
        opposite_sex = 'female' if gender == 'male' else 'male'
        opposite_online = [
            uid for uid, g in self.online_users.items() 
            if g == opposite_sex and uid != user_id
        ]
        
        return {
            'status': 'online',
            'user_id': user_id,
            'opposite_sex_online': len(opposite_online),
            'message': f"Welcome! {len(opposite_online)} amazing {'people' if opposite_sex == 'male' else 'people'} are here."
        }
    
    def user_goes_offline(self, user_id: str) -> bool:
        """Called when a user goes offline"""
        if user_id in self.online_users:
            del self.online_users[user_id]
            return True
        return False
    
    def send_flirt(self, from_user: str, to_user: str, message: str = None) -> Dict:
        """Send a flirt from one user to another"""
        if from_user not in self.profiles or to_user not in self.profiles:
            return {'success': False, 'error': 'User not found'}
        
        from_gender = self.profiles[from_user]['data'].get('gender')
        to_gender = self.profiles[to_user]['data'].get('gender')
        
        # Validate opposite sex
        if from_gender == to_gender:
            return {'success': False, 'error': 'Flirts are for opposite sex connections'}
        
        interaction = {
            'type': InteractionType.FLIRT.value,
            'from': from_user,
            'to': to_user,
            'message': message,
            'timestamp': datetime.now().isoformat(),
            'read': False,
        }
        
        if to_user not in self.interactions:
            self.interactions[to_user] = []
        
        self.interactions[to_user].append(interaction)
        self.profiles[from_user]['interactions_count'] += 1
        
        return {
            'success': True,
            'message': '💝 Your flirt was sent with love',
            'interaction_id': len(self.interactions[to_user]) - 1
        }
    
    def send_kiss(self, from_user: str, to_user: str) -> Dict:
        """Send a kiss - playful affection"""
        if from_user not in self.profiles or to_user not in self.profiles:
            return {'success': False, 'error': 'User not found'}
        
        from_gender = self.profiles[from_user]['data'].get('gender')
        to_gender = self.profiles[to_user]['data'].get('gender')
        
        if from_gender == to_gender:
            return {'success': False, 'error': 'Kisses are for opposite sex connections'}
        
        kiss_variations = ['😘', '🥰', '💋', '❤️', '✨']
        import random
        
        interaction = {
            'type': InteractionType.KISS.value,
            'from': from_user,
            'to': to_user,
            'emoji': random.choice(kiss_variations),
            'timestamp': datetime.now().isoformat(),
        }
        
        if to_user not in self.interactions:
            self.interactions[to_user] = []
        
        self.interactions[to_user].append(interaction)
        
        return {
            'success': True,
            'message': f'{interaction["emoji"]} Kiss sent!',
        }
    
    def get_daily_affirmation(self, user_id: str, gender: str) -> str:
        """Get daily affirmation based on gender and current state"""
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
            "Your intelligence is your superpower. Never dim it for love.",
            "You don't need fixing. You need someone who gets you.",
            "The right one will love your ambition, not fear it.",
            "Your code builds worlds. Your love will too.",
            "Vulnerability isn't weakness—it's where true connection lives.",
            "He's looking for exactly what you have—brilliance wrapped in authenticity.",
            "You deserve someone who matches your energy, not exceeds it.",
            "Today might be the day you meet someone who finally understands.",
        ]
        
        import random
        affirmations = affirmations_female if gender.lower() == 'female' else affirmations_male
        return random.choice(affirmations)
    
    def get_opposite_sex_nearby(self, user_id: str) -> List[Dict]:
        """Get list of opposite sex members currently online"""
        if user_id not in self.profiles:
            return []
        
        user_gender = self.profiles[user_id]['data'].get('gender')
        opposite_sex = 'female' if user_gender == 'male' else 'male'
        
        nearby = []
        for uid, gender in self.online_users.items():
            if gender == opposite_sex and uid != user_id:
                nearby.append({
                    'user_id': uid,
                    'name': self.profiles[uid]['data'].get('name', 'Anonymous'),
                    'status': 'online',
                })
        
        return nearby
    
    def check_connection_state(self, user1: str, user2: str) -> ConnectionState:
        """Determine the current state of connection between two users"""
        # Count interactions
        interactions_count = 0
        
        if user1 in self.interactions:
            interactions_count += sum(1 for i in self.interactions[user1] 
                                    if i['from'] == user2 or i['to'] == user2)
        if user2 in self.interactions:
            interactions_count += sum(1 for i in self.interactions[user2] 
                                    if i['from'] == user1 or i['to'] == user1)
        
        if interactions_count == 0:
            return ConnectionState.DORMANT
        elif interactions_count < 3:
            return ConnectionState.SPARK
        elif interactions_count < 10:
            return ConnectionState.FLAME
        elif interactions_count < 25:
            return ConnectionState.BONFIRE
        else:
            return ConnectionState.ETERNAL


if __name__ == '__main__':
    engine = LoveJoyEngine()
    print("🌹 LoveJoy Engine initialized")
    print("In the name of love, we code.")
