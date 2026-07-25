"""Presence Detection Module

Detects when opposite sex members are online and alerts users
without being intrusive or overwhelming.
"""

from datetime import datetime
from typing import Dict, List
from enum import Enum


class NotificationIntensity(Enum):
    """How prominent the notification should be"""
    SILENT = "silent"           # Background update only
    SUBTLE = "subtle"           # Gentle notification
    MODERATE = "moderate"       # Standard notification
    VIBRANT = "vibrant"         # Eye-catching but not annoying


class PresenceDetector:
    """Detects and manages online presence of opposite sex members"""
    
    def __init__(self):
        self.online_males = {}
        self.online_females = {}
        self.notifications_sent = {}  # Track notifications to avoid spam
        self.presence_history = {}    # Historical presence data
    
    def male_comes_online(self, male_profile: Dict) -> Dict:
        """A male user comes online"""
        user_id = male_profile['user_id']
        self.online_males[user_id] = {
            'profile': male_profile,
            'came_online': datetime.now(),
            'last_seen': datetime.now(),
        }
        
        # Notify interested females
        nearby_females = self._get_interested_females(male_profile)
        
        return {
            'status': 'online',
            'user_id': user_id,
            'gender': 'male',
            'nearby_opposite_sex': len(nearby_females),
            'notifications_to_send': nearby_females,
        }
    
    def female_comes_online(self, female_profile: Dict) -> Dict:
        """A female user comes online"""
        user_id = female_profile['user_id']
        self.online_females[user_id] = {
            'profile': female_profile,
            'came_online': datetime.now(),
            'last_seen': datetime.now(),
        }
        
        # Notify interested males
        nearby_males = self._get_interested_males(female_profile)
        
        return {
            'status': 'online',
            'user_id': user_id,
            'gender': 'female',
            'nearby_opposite_sex': len(nearby_males),
            'notifications_to_send': nearby_males,
        }
    
    def male_goes_offline(self, user_id: str) -> Dict:
        """A male user goes offline"""
        if user_id in self.online_males:
            offline_data = self.online_males[user_id]
            del self.online_males[user_id]
            
            return {
                'status': 'offline',
                'user_id': user_id,
                'gender': 'male',
                'was_online_for': self._calculate_duration(
                    offline_data['came_online']
                ),
            }
        return {'error': 'User not found'}
    
    def female_goes_offline(self, user_id: str) -> Dict:
        """A female user goes offline"""
        if user_id in self.online_females:
            offline_data = self.online_females[user_id]
            del self.online_females[user_id]
            
            return {
                'status': 'offline',
                'user_id': user_id,
                'gender': 'female',
                'was_online_for': self._calculate_duration(
                    offline_data['came_online']
                ),
            }
        return {'error': 'User not found'}
    
    def get_online_opposite_sex(self, user_id: str, gender: str) -> List[Dict]:
        """Get list of online opposite sex users"""
        if gender.lower() == 'male':
            return [
                {
                    'user_id': uid,
                    'name': data['profile'].get('name'),
                    'bio': data['profile'].get('bio'),
                    'interests': data['profile'].get('interests'),
                    'came_online': data['came_online'].isoformat(),
                }
                for uid, data in self.online_females.items()
            ]
        else:
            return [
                {
                    'user_id': uid,
                    'name': data['profile'].get('name'),
                    'bio': data['profile'].get('bio'),
                    'interests': data['profile'].get('interests'),
                    'came_online': data['came_online'].isoformat(),
                }
                for uid, data in self.online_males.items()
            ]
    
    def generate_presence_notification(
        self,
        about_user: Dict,
        to_user: str,
        intensity: NotificationIntensity = NotificationIntensity.SUBTLE
    ) -> Dict:
        """Generate a presence notification"""
        
        messages = {
            NotificationIntensity.SILENT: f"{about_user['name']} is online",
            NotificationIntensity.SUBTLE: f"🌸 {about_user['name']} just came online",
            NotificationIntensity.MODERATE: f"✨ {about_user['name']} is here! Say hi?",
            NotificationIntensity.VIBRANT: f"🔥 {about_user['name']} arrived! Connect now!",
        }
        
        return {
            'type': 'presence_notification',
            'about_user_id': about_user['user_id'],
            'to_user_id': to_user,
            'message': messages[intensity],
            'intensity': intensity.value,
            'action': 'View Profile',
            'timestamp': datetime.now().isoformat(),
        }
    
    def _get_interested_females(self, male_profile: Dict) -> List[Dict]:
        """Get females who might be interested in this male"""
        interested = []
        # Simple compatibility check based on interests
        male_interests = set(male_profile.get('interests', []))
        
        for fid, female_data in self.online_females.items():
            female_interests = set(female_data['profile'].get('interests', []))
            common_interests = male_interests.intersection(female_interests)
            
            if len(common_interests) > 0:
                interested.append({
                    'user_id': fid,
                    'notification': self.generate_presence_notification(
                        male_profile,
                        fid,
                        NotificationIntensity.SUBTLE
                    )
                })
        
        return interested
    
    def _get_interested_males(self, female_profile: Dict) -> List[Dict]:
        """Get males who might be interested in this female"""
        interested = []
        # Simple compatibility check based on interests
        female_interests = set(female_profile.get('interests', []))
        
        for mid, male_data in self.online_males.items():
            male_interests = set(male_data['profile'].get('interests', []))
            common_interests = female_interests.intersection(male_interests)
            
            if len(common_interests) > 0:
                interested.append({
                    'user_id': mid,
                    'notification': self.generate_presence_notification(
                        female_profile,
                        mid,
                        NotificationIntensity.SUBTLE
                    )
                })
        
        return interested
    
    def _calculate_duration(self, came_online: datetime) -> str:
        """Calculate how long someone was online"""
        duration = datetime.now() - came_online
        minutes = int(duration.total_seconds() / 60)
        
        if minutes < 1:
            return "Less than a minute"
        elif minutes == 1:
            return "1 minute"
        elif minutes < 60:
            return f"{minutes} minutes"
        else:
            hours = int(minutes / 60)
            remaining_minutes = minutes % 60
            return f"{hours}h {remaining_minutes}m"
    
    def get_online_status_summary(self) -> Dict:
        """Get a summary of who's online"""
        return {
            'males_online': len(self.online_males),
            'females_online': len(self.online_females),
            'total_online': len(self.online_males) + len(self.online_females),
            'potential_connections': len(self.online_males) * len(self.online_females),
        }


if __name__ == '__main__':
    detector = PresenceDetector()
    print("🌹 Presence Detector initialized")
