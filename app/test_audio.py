#!/usr/bin/env python3
"""
Test script for audio functionality
This script helps verify that the audio transcription is working correctly.
"""

import os
import requests
import json
from config import Config

def test_audio_functionality():
    """Test the audio functionality of the application"""
    
    print("🔍 Testing Audio Functionality")
    print("=" * 50)
    
    # Check if AssemblyAI API key is configured
    if not Config.ASSEMBLYAI_API_KEY:
        print("❌ ASSEMBLYAI_API_KEY not configured")
        print("   Please add ASSEMBLYAI_API_KEY to your .env file")
        print("   Get your API key from: https://www.assemblyai.com/")
        return False
    
    print("✅ AssemblyAI API key is configured")
    
    # Test the health endpoint
    try:
        response = requests.get('http://127.0.0.1:5000/health')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed")
            print(f"   Gemini AI: {'✅' if data.get('gemini_api_key_configured') else '❌'}")
            print(f"   AssemblyAI: {'✅' if data.get('assemblyai_api_key_configured') else '❌'}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to the application")
        print("   Make sure the application is running: python run.py")
        return False
    
    # Test AssemblyAI endpoint
    try:
        response = requests.get('http://127.0.0.1:5000/test-assemblyai')
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 'success':
                print("✅ AssemblyAI test passed")
            else:
                print(f"❌ AssemblyAI test failed: {data.get('message')}")
                return False
        else:
            print(f"❌ AssemblyAI test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ AssemblyAI test error: {str(e)}")
        return False
    
    print("\n🎉 Audio functionality is ready!")
    print("\n📝 Next steps:")
    print("   1. Open http://127.0.0.1:5000 in your browser")
    print("   2. Click the microphone button to record audio")
    print("   3. Or visit http://127.0.0.1:5000/test-page for testing")
    print("   4. Speak clearly and test the transcription")
    
    return True

if __name__ == "__main__":
    test_audio_functionality() 