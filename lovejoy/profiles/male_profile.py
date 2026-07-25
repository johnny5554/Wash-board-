"""Male Developer Profile Module

Handles male-specific features:
- Profile customization for men
- Male-specific affirmations and messaging
- Presence broadcasting to female users
- Male interaction patterns
"""

from datetime import datetime
from typing import Dict, Optional


class MaleProfile:
    """Represents a male developer in the LoveJoy ecosystem"""
    
    def __init__(self, user_id: str, name: str, bio: str, interests: list):
        self.user_id = user_id
        self.name = name
        self.bio = bio
        self.interests = interests
        self.gender = 'male'
        self.created_at = datetime.now()
        self.is_online = False
        self.seeking = "Genuine connection with intelligence"
        self.looking_for = {
            'qualities': ['authentic', 'intelligent', 'passionate'],
            'interests_alignment': True,
            'growth_minded': True,
        }
        
    def come_online(self) -> Dict:
        """When a male user comes online"""
        self.is_online = True
        return {
            'status': 'online',
            'gender': self.gender,
            'user_id': self.user_id,
            'message': f"Hey {self.name}! You're looking good today. Ready to make some real connections?",
            'inspiration': self._get_daily_inspiration(),
        }
    
    def go_offline(self) -> Dict:
        """When a male user goes offline"""
        self.is_online = False
        return {
            'status': 'offline',
            'user_id': self.user_id,
            'message': 'Thanks for sharing your heart today. See you soon.',
        }
    
    def _get_daily_inspiration(self) -> str:
        """Male-specific daily inspiration"""
        inspirations = [
            "Real strength? Being yourself. That's what makes you attractive.",
            "She doesn't need perfect. She needs authentic.",
            "Your vulnerabilities aren't flaws—they're features.",
            "Today could be the day. Be ready, be real, be you.",
            "Love isn't about winning. It's about choosing each other, every day.",
            "Your code might fail, but your heart? Never bet against it.",
            "Confidence comes from knowing exactly who you are. That's attractive.",
            "She's waiting for someone just like you. Don't keep her waiting.",
        ]
        import random
        return random.choice(inspirations)
    
    def initiate_flirt(self, to_user: str, message: Optional[str] = None) -> Dict:
        """Initiate a flirt interaction"""
        if not self.is_online:
            return {'success': False, 'error': 'Come online to flirt'}
        
        default_messages = [
            f"Hey, I noticed your profile and I'm impressed.",
            f"Your passion about {self.interests[0] if self.interests else 'what you do'} is inspiring.",
            f"I'd love to know more about you.",
        ]
        
        flirt_message = message or default_messages[0]
        
        return {
            'success': True,
            'type': 'flirt',
            'from_user': self.user_id,
            'to_user': to_user,
            'message': flirt_message,
            'emoji': '💝',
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
            'message': 'A kiss to brighten your day 💫',
            'timestamp': datetime.now().isoformat(),
        }
    
    def receive_flirt(self, from_user: str, message: str) -> Dict:
        """Receive a flirt from a female user"""
        return {
            'type': 'flirt_received',
            'from_user': from_user,
            'message': message,
            'notification': '✨ Someone is interested in you!',
            'timestamp': datetime.now().isoformat(),
        }
    
    def receive_kiss(self, from_user: str, emoji: str) -> Dict:
        """Receive a kiss from a female user"""
        return {
            'type': 'kiss_received',
            'from_user': from_user,
            'emoji': emoji,
            'notification': f'{emoji} Someone sent you affection!',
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
    
    def get_subtle_notification_for_nearby_female(self, female_profile: Dict) -> Dict:
        """Get a subtle notification when a female user is online nearby"""
        return {
            'type': 'presence_notification',
            'message': f"🌸 {female_profile.get('name', 'Someone amazing')} is now online",
            'subtitle': f"Interested in {', '.join(female_profile.get('interests', [])[:2])}?",
            'action': 'View Profile',
            'intensity': 'subtle',
            'timestamp': datetime.now().isoformat(),
        }


if __name__ == '__main__':
    # Example usage
    profile = MaleProfile(
        user_id='male_001',
        name='Alex',
        bio='Software Engineer passionate about building beautiful things',
        interests=['coding', 'design', 'philosophy', 'hiking']
    )
    
    print("Male Profile Created")
    print(profile.come_online())
