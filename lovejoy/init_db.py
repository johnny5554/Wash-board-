"""Database initialization and migrations"""

from app import db, app
from models import User, Profile, Interaction, Connection, Affirmation, Match

def init_db():
    """Initialize the database"""
    with app.app_context():
        print("\n" + "="*60)
        print("💝 Initializing LoveJoy Database 💝")
        print("="*60)
        
        # Create all tables
        db.create_all()
        print("✅ Database tables created successfully")
        print("\nTables created:")
        print("  - users")
        print("  - profiles")
        print("  - interactions")
        print("  - connections")
        print("  - affirmations")
        print("  - matches")
        
        print("\n" + "="*60)
        print("Database initialization complete!")
        print("Ready to spread love. ❤️")
        print("="*60 + "\n")

if __name__ == '__main__':
    init_db()
