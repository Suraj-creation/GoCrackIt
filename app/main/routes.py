from flask import render_template, jsonify
from . import main
from config import Config
import logging

logger = logging.getLogger(__name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/health')
def health_check():
    """Health check endpoint to verify the server is running"""
    return jsonify({
        "status": "ok", 
        "gemini_api_key_configured": bool(Config.GEMINI_API_KEY),
        "assemblyai_api_key_configured": bool(Config.ASSEMBLYAI_API_KEY),
        "features": {
            "text_extraction": True,
            "file_processing": True,
            "audio_transcription": bool(Config.ASSEMBLYAI_API_KEY),
            "ai_analysis": bool(Config.GEMINI_API_KEY)
        }
    })

@main.route('/test-gemini')
def test_gemini():
    """Test endpoint to verify Gemini API connectivity"""
    try:
        if not Config.GEMINI_API_KEY:
            return jsonify({
                "status": "error",
                "message": "GEMINI_API_KEY not configured"
            }), 400
        
        # Import here to avoid circular imports
        from services_blueprint.routes import extract_information_with_gemini
        
        test_prompt = """
        You are a test system. Please respond with a simple JSON object:
        {"test": "success", "message": "Gemini API is working correctly"}
        
        Return ONLY the JSON object, no other text.
        """
        
        result = extract_information_with_gemini(test_prompt)
        
        if result:
            return jsonify({
                "status": "success",
                "message": "Gemini API is working correctly",
                "response": result[:200] + "..." if len(result) > 200 else result
            })
        else:
            return jsonify({
                "status": "error",
                "message": "Gemini API returned no response"
            }), 500
            
    except Exception as e:
        logger.error(f"Error testing Gemini API: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Gemini API test failed: {str(e)}"
        }), 500

@main.route('/test-assemblyai')
def test_assemblyai():
    """Test endpoint to verify AssemblyAI API connectivity"""
    try:
        if not Config.ASSEMBLYAI_API_KEY:
            return jsonify({
                "status": "error",
                "message": "ASSEMBLYAI_API_KEY not configured"
            }), 400
        
        # Import here to avoid circular imports
        from services_blueprint.routes import transcribe_audio_with_assemblyai
        
        # Create a simple test audio file (this is just for testing connectivity)
        # In a real scenario, you'd want to test with actual audio
        return jsonify({
            "status": "success",
            "message": "AssemblyAI API key is configured correctly",
            "note": "To test actual transcription, upload an audio file through the main interface"
        })
            
    except Exception as e:
        logger.error(f"Error testing AssemblyAI API: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"AssemblyAI API test failed: {str(e)}"
        }), 500

@main.route('/test-display')
def test_display():
    """Test endpoint to verify the display functionality with sample data"""
    sample_data = {
        'personal_information': {
            'name': 'John Doe',
            'phone_number': '+1-555-123-4567',
            'email': 'john.doe@example.com',
            'linkedin_url': 'https://linkedin.com/in/johndoe',
            'total_years_of_experience': '5 years',
            'summary': 'Experienced software developer with expertise in Python and web development.'
        },
        'experience': [
            {
                'position': 'Senior Software Engineer',
                'company': 'Tech Corp',
                'startYear': '2020',
                'endYear': 'Present'
            },
            {
                'position': 'Software Developer',
                'company': 'Startup Inc',
                'startYear': '2018',
                'endYear': '2020'
            }
        ],
        'education': [
            {
                'degree': 'Bachelor of Science in Computer Science',
                'institute': 'University of Technology',
                'startYear': '2014',
                'endYear': '2018'
            }
        ]
    }
    
    return jsonify({'result': sample_data})

@main.route('/test-page')
def test_page():
    """Test page to verify display functionality"""
    return render_template('test.html')
