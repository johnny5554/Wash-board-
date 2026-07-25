#!/usr/bin/env python3
"""LoveJoy Language - Main Entry Point

Starts the complete LoveJoy platform with:
- Core engine
- Web interface
- Real-time notifications
- Profile management
"""

import sys
from datetime import datetime
from core.engine import LoveJoyEngine
from profiles.male_profile import MaleProfile
from profiles.female_profile import FemaleProfile
from connections.presence_detector import PresenceDetector


class LoveJoyPlatform:
    """Main platform orchestrator"""
    
    def __init__(self):
        self.engine = LoveJoyEngine()
        self.presence_detector = PresenceDetector()
        self.users = {}
        
    def display_welcome(self):
        """Display beautiful welcome message"""
        print("\n" + "="*60)
        print("" * 20 + "💝 LOVEJOY LANGUAGE 💝")
        print("="*60)
        print("\n  In the name of love, we code.")
        print("\n  A revolutionary platform for developers to find")
        print("  genuine, meaningful connections.")
        print("\n  Welcome to LoveJoy v1.0")
        print("\n" + "="*60 + "\n")
    
    def create_demo_profiles(self):
        """Create demo profiles for testing"""
        # Male profiles
        males = [
            MaleProfile(
                'male_001',
                'Alex',
                'Full-stack engineer passionate about building beautiful things',
                ['coding', 'design', 'philosophy', 'hiking']
            ),
            MaleProfile(
                'male_002',
                'Marcus',
                'Data scientist exploring human connections through code',
                ['machine-learning', 'poetry', 'coffee', 'travel']
            ),
        ]
        
        # Female profiles
        females = [
            FemaleProfile(
                'female_001',
                'Jordan',
                'Product Manager creating solutions that matter',
                ['technology', 'innovation', 'art', 'coffee']
            ),
            FemaleProfile(
                'female_002',
                'Riley',
                'DevOps engineer and philosophy enthusiast',
                ['coding', 'philosophy', 'hiking', 'music']
            ),
        ]
        
        # Register all profiles
        for male in males:
            self.users[male.user_id] = male
        for female in females:
            self.users[female.user_id] = female
        
        print("✅ Demo profiles created:")
        for male in males:
            print(f"   - {male.name} (Male)")
        for female in females:
            print(f"   - {female.name} (Female)")
    
    def simulate_session(self):
        """Simulate a live session"""
        print("\n" + "-"*60)
        print("🔄 SIMULATING LIVE SESSION")
        print("-"*60 + "\n")
        
        # Alex (male) comes online
        print("1️⃣ Alex comes online...")
        alex = self.users['male_001']
        alex_online = alex.come_online()
        print(f"   Status: {alex_online['status']}")
        print(f"   Inspiration: {alex_online['inspiration']}")
        
        # Jordan (female) comes online
        print("\n2️⃣ Jordan comes online...")
        jordan = self.users['female_001']
        jordan_online = jordan.come_online()
        print(f"   Status: {jordan_online['status']}")
        print(f"   Inspiration: {jordan_online['inspiration']}")
        
        # Subtle notification: Alex sees Jordan is online
        print("\n3️⃣ Alex receives a subtle notification...")
        notification = alex.get_subtle_notification_for_nearby_female(jordan.get_profile_data())
        print(f"   {notification['message']}")
        print(f"   {notification['subtitle']}")
        
        # Alex sends a flirt
        print("\n4️⃣ Alex sends a flirt...")
        flirt = alex.initiate_flirt(
            'female_001',
            "Your approach to innovation is inspiring. I'd love to chat."
        )
        print(f"   Message: {flirt['message']}")
        print(f"   Emoji: {flirt['emoji']}")
        
        # Jordan receives the flirt
        print("\n5️⃣ Jordan receives the flirt...")
        flirt_received = jordan.receive_flirt(flirt['from_user'], flirt['message'])
        print(f"   {flirt_received['notification']}")
        print(f"   From: {flirt['from_user']}")
        
        # Jordan responds with a kiss
        print("\n6️⃣ Jordan sends a kiss back...")
        kiss = jordan.send_kiss('male_001')
        print(f"   {kiss['emoji']} {kiss['message']}")
        
        # Alex receives the kiss
        print("\n7️⃣ Alex receives the kiss...")
        kiss_received = alex.receive_kiss(kiss['from_user'], kiss['emoji'])
        print(f"   {kiss_received['notification']}")
        
        print("\n" + "-"*60)
        print("💕 Connection established!")
        print("-"*60 + "\n")
    
    def show_online_status(self):
        """Show who's currently online"""
        print("\n" + "-"*60)
        print("👥 ONLINE STATUS")
        print("-"*60 + "\n")
        
        online_males = [user for uid, user in self.users.items() 
                       if uid.startswith('male_') and user.is_online]
        online_females = [user for uid, user in self.users.items() 
                         if uid.startswith('female_') and user.is_online]
        
        print(f"Males online: {len(online_males)}")
        for male in online_males:
            print(f"  - {male.name}")
        
        print(f"\nFemales online: {len(online_females)}")
        for female in online_females:
            print(f"  - {female.name}")
        
        print(f"\nPotential connections: {len(online_males) * len(online_females)}")
    
    def run(self):
        """Run the platform"""
        self.display_welcome()
        self.create_demo_profiles()
        self.simulate_session()
        self.show_online_status()
        
        print("\n" + "="*60)
        print("🌹 LoveJoy Platform is ready to connect hearts")
        print("="*60)
        print("\n📍 In development:")
        print("   - Web interface (http://localhost:7777)")
        print("   - Real-time notifications via WebSocket")
        print("   - Advanced matching algorithm")
        print("   - Mobile app (iOS/Android)")
        print("\n" + "="*60 + "\n")


if __name__ == '__main__':
    platform = LoveJoyPlatform()
    platform.run()
