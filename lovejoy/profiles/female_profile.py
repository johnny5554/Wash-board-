"""Female Developer Profile Module

Handles female-specific features:
- Profile customization for women
- Female-specific affirmations and messaging
- Presence broadcasting to male users
- Female interaction patterns
"""

from datetime import datetime
from typing import Dict, Optional


class FemaleProfile:
    """Represents a female developer in the LoveJoy ecosystem"""
    
    def __init__(self, user_id: str, name: str, bio: str, interests: list):
        self.user_id = user_id
        self.name = name
        self.bio = bio
        self.interests = interests
        self.gender = 'female'
        self.created_at = datetime.now()
        self.is_online = False
        self.seeking = "A partner who understands ambition and authenticity"
        self.looking_for = {
            'qualities': ['genuine', 'intelligent', 'ambitious'],
            'values_alignment': True,
            'emotional_maturity': True,
        }
        
    def come_online(self) -> Dict:
        """When a female user comes online"""
        self.is_online = True
        return {
            'status': 'online',
            'gender': self.gender,
            'user_id': self.user_id,
            'message': f"Welcome back, {self.name}! You deserve amazing things today.",
            'inspiration': self._get_daily_inspiration(),
        }
    
    def go_offline(self) -> Dict:
        """When a female user goes offline"""
        self.is_online = False
        return {
            'status': 'offline',
            'user_id': self.user_id,
            'message': 'You glowed today. Keep shining. 🌟',
        }
    
    def _get_daily_inspiration(self) -> str:
        """Female-specific daily inspiration"""
        inspirations = [
            "Never dim your light for someone who can't handle your brilliance.",
            "Your ambition is attractive. Don't apologize for it.",
            "Real love respects your hustle and your heart.",
            "Someone is looking for exactly your kind of magic.",
            "Your value isn't negotiable. Neither should your relationship be.",
            "Confidence looks good on you. Wear it proudly.",
            "Today, someone might realize why he's been waiting.",
            "Your worth is not determined by relationship status. Own that.",
        ]
        import random
        return random.choice(inspirations)
    
    def initiate_flirt(self, to_user: str, message: Optional[str] = None) -> Dict:
        """Initiate a flirt interaction"""
        if not self.is_online:
            return {'success': False, 'error': 'Come online to flirt'}
        
        default_messages = [
            f"I'm intrigued by what you shared about yourself.",
            f"Your passion is inspiring. I'd love to know more.",
            f"Something tells me we might have great conversations.",
        ]
        
        flirt_message = message or default_messages[0]
        
        return {
            'success': True,
            'type': 'flirt',
            'from_user': self.user_id,
            'to_user': to_user,
            'message': flirt_message,
            'emoji': '💕',
            'timestamp': datetime.now().isoformat(),
        }
    
    def send_kiss(self, to_user: str) -> Dict:
        """Send a playful kiss"""
        kiss_emojis = ['😘', '💋', '🥰', '✨', '❤️']
        import random
        
        return {
            'success': True,
            'type': 'kiss',
            'from_user': self.user_id,
            'to_user': to_user,
            'emoji': random.choice(kiss_emojis),
            'message': 'Just thinking of you 💫',
            'timestamp': datetime.now().isoformat(),
        }
    
    def receive_flirt(self, from_user: str, message: str) -> Dict:
        """Receive a flirt from a male user"""
        return {
            'type': 'flirt_received',
            'from_user': from_user,
            'message': message,
            'notification': '💝 Someone has their eye on you!',
            'timestamp': datetime.now().isoformat(),
        }
    
    def receive_kiss(self, from_user: str, emoji: str) -> Dict:
        """Receive a kiss from a male user"""
        return {
            'type': 'kiss_received',
            'from_user': from_user,
            'emoji': emoji,
            'notification': f'{emoji} You just received something sweet!',
            'timestamp': datetime.now().isoformat(),
        }
    
    def get_profile_data(self) -> Dict:
        """Get complete profile data for display"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'gender': self.gender,
            'bio': self.bio,
            'interests': self.interests,
            'seeking': self.seeking,
            'looking_for': self.looking_for,
            'is_online': self.is_online,
            'created_at': self.created_at.isoformat(),
        }
    
    def get_subtle_notification_for_nearby_male(self, male_profile: Dict) -> Dict:
        """Get a subtle notification when a male user is online nearby"""
        return {
            'type': 'presence_notification',
            'message': f"🔥 {male_profile.get('name', 'Someone interesting')} just came online",
            'subtitle': f"Loves {', '.join(male_profile.get('interests', [])[:2])}. Sounds interesting?",
            'action': 'View Profile',
            'intensity': 'subtle',
            'timestamp': datetime.now().isoformat(),
        }


if __name__ == '__main__':
    # Example usage
    profile = FemaleProfile(
        user_id='female_001',
        name='Jordan',
        bio='Product Manager creating solutions that matter',
        interests=['technology', 'innovation', 'art', 'travel']
    )
    
    print("Female Profile Created")
    print(profile.come_online())
