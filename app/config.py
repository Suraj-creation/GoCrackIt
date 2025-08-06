import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    ASSEMBLYAI_API_KEY = os.environ.get('ASSEMBLYAI_API_KEY')
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        missing_keys = []
        
        if not cls.GEMINI_API_KEY:
            missing_keys.append('GEMINI_API_KEY')
        
        if missing_keys:
            print("⚠️  WARNING: Missing required API keys:")
            for key in missing_keys:
                print(f"   - {key}")
            print("\n📝 Please create a .env file with your API keys.")
            print("   See SETUP_GUIDE.md for detailed instructions.")
            print("   Get Gemini API key from: https://makersuite.google.com/app/apikey")
            return False
        
        print("✅ Configuration validated successfully!")
        return True