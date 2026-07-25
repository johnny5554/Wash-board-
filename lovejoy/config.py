"""Environment configuration for LoveJoy"""

import os
from dotenv import load_dotenv

load_dotenv()

# Flask Configuration
FLASK_ENV = os.getenv('FLASK_ENV', 'development')
FLASK_DEBUG = os.getenv('FLASK_DEBUG', True)
SECRET_KEY = os.getenv('SECRET_KEY', 'lovejoy-secret-key-change-in-production')

# Database Configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://lovejoy:lovejoy@localhost:5432/lovejoy_db')

# Celery Configuration (for background tasks)
CELERY_BROKER_URL = os.getenv('CELERY_BROKER_URL', 'redis://localhost:6379/0')
CELERY_RESULT_BACKEND = os.getenv('CELERY_RESULT_BACKEND', 'redis://localhost:6379/0')

# Server Configuration
SERVER_HOST = os.getenv('SERVER_HOST', '0.0.0.0')
SERVER_PORT = os.getenv('SERVER_PORT', 5000)

# JWT Configuration
JWT_SECRET = os.getenv('JWT_SECRET', 'jwt-secret-key')
JWT_EXPIRATION_HOURS = int(os.getenv('JWT_EXPIRATION_HOURS', 24))

# Email Configuration
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))
SMTP_USERNAME = os.getenv('SMTP_USERNAME', '')
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD', '')

# AWS S3 (for avatar uploads)
AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID', '')
AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY', '')
AWS_BUCKET_NAME = os.getenv('AWS_BUCKET_NAME', 'lovejoy-avatars')

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                     💝 LOVEJOY CONFIGURATION LOADED 💝                      ║
╠════════════════════════════════════════════════════════════════════════════╣
║                   "In the name of love, we code."                           ║
╚════════════════════════════════════════════════════════════════════════════╝
""")
