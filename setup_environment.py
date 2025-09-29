#!/usr/bin/env python3
"""
Setup script for Heart Sound Analyzer
This script helps set up the required environment and dependencies
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required Python packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    return True

def setup_twilio():
    """Guide user through Twilio setup"""
    print("\n📱 SMS Notification Setup (Twilio)")
    print("=" * 50)
    print("To enable SMS notifications, you need to:")
    print("1. Sign up for a Twilio account at https://www.twilio.com")
    print("2. Get your Account SID and Auth Token from the Twilio Console")
    print("3. Purchase a Twilio phone number")
    print("4. Set the following environment variables:")
    print("   - TWILIO_ACCOUNT_SID")
    print("   - TWILIO_AUTH_TOKEN") 
    print("   - TWILIO_PHONE_NUMBER")
    print("\nExample:")
    print("export TWILIO_ACCOUNT_SID='your_account_sid_here'")
    print("export TWILIO_AUTH_TOKEN='your_auth_token_here'")
    print("export TWILIO_PHONE_NUMBER='+1234567890'")
    print("\nNote: Without these credentials, SMS notifications will not work.")

def check_audio_support():
    """Check if audio libraries are available"""
    print("\n🎵 Checking audio support...")
    try:
        import wave
        import numpy as np
        from scipy import signal
        print("✅ Audio processing libraries are available!")
        return True
    except ImportError as e:
        print(f"❌ Missing audio library: {e}")
        return False

def main():
    print("🏥 Heart Sound Analyzer Setup")
    print("=" * 40)
    
    # Install requirements
    if not install_requirements():
        return
    
    # Check audio support
    if not check_audio_support():
        print("Please install missing audio libraries.")
        return
    
    # Setup Twilio guide
    setup_twilio()
    
    print("\n🚀 Setup Complete!")
    print("To run the application:")
    print("1. Set up your Twilio credentials (optional)")
    print("2. Run: python app.py")
    print("3. Open http://localhost:5000 in your browser")
    print("\n⚠️  Medical Disclaimer:")
    print("This is a demonstration application and should not be used")
    print("for actual medical diagnosis. Always consult healthcare professionals.")

if __name__ == "__main__":
    main()
