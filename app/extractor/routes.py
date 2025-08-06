import json
import logging
from flask import request, jsonify
from . import extractor
from services_blueprint.routes import extract_text_from_file, extract_information_with_gemini, transcribe_audio_with_assemblyai
import os
from config import Config

# Set up logging
logger = logging.getLogger(__name__)

@extractor.route('/', methods=['POST'])
def extract():
    try:
        text = request.form.get('text')
        file = request.files.get('file')
        audio = request.files.get('audio')
        content = ""

        # Handle audio input first
        if audio:
            # Check if AssemblyAI API key is configured
            if not Config.ASSEMBLYAI_API_KEY:
                return jsonify({
                    'error': 'Audio transcription requires AssemblyAI API key. Please configure ASSEMBLYAI_API_KEY in your .env file.'
                }), 400
            
            # Validate audio file
            if audio.filename == '':
                return jsonify({'error': 'No audio file selected.'}), 400
            
            # Check file extension
            allowed_audio_extensions = {'.wav', '.mp3', '.m4a', '.aac', '.ogg', '.flac'}
            file_extension = os.path.splitext(audio.filename.lower())[1]
            if file_extension not in allowed_audio_extensions:
                return jsonify({
                    'error': f'Unsupported audio format: {file_extension}. Supported formats: {", ".join(allowed_audio_extensions)}'
                }), 400
            
            content = transcribe_audio_with_assemblyai(audio)
            if not content:
                return jsonify({
                    'error': 'Failed to transcribe audio. Please check your AssemblyAI API key and try again.'
                }), 400
            
            logger.info(f"Successfully transcribed audio: {len(content)} characters")
            
        # Handle file upload
        elif file:
            if file.filename == '':
                return jsonify({'error': 'No file selected.'}), 400
                
            content = extract_text_from_file(file)
            if not content:
                return jsonify({
                    'error': f'Failed to extract text from file {file.filename}. Please check if the file is supported and not corrupted.'
                }), 400
                
            logger.info(f"Successfully extracted text from file: {len(content)} characters")
            
        # Handle text input
        elif text:
            content = text.strip()
            if not content:
                return jsonify({'error': 'Text input is empty.'}), 400
                
            logger.info(f"Processing text input: {len(content)} characters")
            
        else:
            return jsonify({
                'error': 'No input provided. Please provide text, upload a file, or record audio.'
            }), 400

        if not content or not content.strip():
            return jsonify({'error': 'No text could be extracted from the input.'}), 400

        # Create a more robust prompt for Gemini
        prompt = f"""
You are a professional information extraction system. Your task is to extract specific information from the provided document/text and return it as a single, valid JSON object.

CRITICAL INSTRUCTIONS:
- Return ONLY a single JSON object.
- Do NOT include any text, notes, or explanations outside of the JSON object.
- Do NOT use markdown formatting like ```json.

Extract the following information and structure it in a JSON object with three main keys: "personal_information", "experience", and "education".

1.  **personal_information**: An object containing:
    *   `name`: The person's full name.
    *   `phone_number`: The phone number. Validate against common formats (e.g., US/Canada: 10 digits, UK: 10 digits starting with 7, India: 10 digits starting with 6-9, Thailand: 8 digits starting with 6, 8, or 9).
    *   `email`: The email address.
    *   `linkedin_url`: The LinkedIn profile URL.
    *   `total_years_of_experience`: The total years of professional experience.
    *   `summary`: A brief bio or summary.

2.  **experience**: A JSON array of all work experience entries. Each entry should be an object with:
    *   `position`: The job title.
    *   `company`: The company name.
    *   `startYear`: The start year.
    *   `endYear`: The end year (use "Present" if current).

3.  **education**: A JSON array of all education entries. Each entry should be an object with:
    *   `degree`: The degree or qualification.
    *   `institute`: The name of the institution.
    *   `startYear`: The start year.
    *   `endYear`: The end year.

RULES:
- If any field is not found, set its value to "Not specified".
- If no experience or education entries are found, return an empty array for the respective key (e.g., `"experience": []`).

Here is the document to analyze:
{content}
"""

        result = extract_information_with_gemini(prompt)
        
        if not result:
            return jsonify({'error': 'AI extraction failed. Please check your Gemini API key and try again.'}), 400

        # Clean and parse the JSON response
        try:
            # Remove markdown code blocks if present
            cleaned_result = result.strip()
            if cleaned_result.startswith("```json"):
                cleaned_result = cleaned_result[7:-3].strip()
            elif cleaned_result.startswith("```"):
                cleaned_result = cleaned_result[3:-3].strip()

            # Parse the JSON response
            structured_result = json.loads(cleaned_result)

            # Ensure all required fields exist
            required_personal_fields = ['name', 'phone_number', 'email', 'linkedin_url', 'total_years_of_experience', 'summary']
            if 'personal_information' not in structured_result:
                structured_result['personal_information'] = {}
            for field in required_personal_fields:
                if field not in structured_result['personal_information']:
                    structured_result['personal_information'][field] = 'Not specified'
            
            if 'experience' not in structured_result:
                structured_result['experience'] = []
            
            if 'education' not in structured_result:
                structured_result['education'] = []

            return jsonify({'result': structured_result})

        except json.JSONDecodeError as e:
            return jsonify({
                'error': 'Failed to parse AI response. The AI returned invalid JSON.',
                'details': str(e),
                'raw_response': result[:500] + "..." if len(result) > 500 else result
            }), 500
            
        except Exception as e:
            import traceback
            return jsonify({'error': 'An unexpected error occurred while processing the AI response.'}), 500
        
    except Exception as e:
        import traceback
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500
