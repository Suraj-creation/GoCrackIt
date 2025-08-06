from flask import current_app
import google.generativeai as genai
from PyPDF2 import PdfReader
from docx import Document
from PIL import Image
import pytesseract
import assemblyai as aai
import logging
from . import services_blueprint

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_text_from_file(file):
    try:
        if file.filename.endswith('.pdf'):
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            logger.info(f"Successfully extracted text from PDF: {len(text)} characters")
            return text
        elif file.filename.endswith('.docx'):
            doc = Document(file)
            text = ""
            for para in doc.paragraphs:
                text += para.text + "\n"
            logger.info(f"Successfully extracted text from DOCX: {len(text)} characters")
            return text
        elif file.filename.endswith(('.png', '.jpg', '.jpeg')):
            image = Image.open(file)
            text = pytesseract.image_to_string(image)
            logger.info(f"Successfully extracted text from image: {len(text)} characters")
            return text
        else:
            logger.warning(f"Unsupported file type: {file.filename}")
            return None
    except Exception as e:
        logger.error(f"Error extracting text from file {file.filename}: {str(e)}")
        return None

def extract_information_with_gemini(text):
    try:
        # Get API key from config
        api_key = current_app.config.get('GEMINI_API_KEY')
        
        if not api_key:
            logger.error("GEMINI_API_KEY not found in configuration")
            return None
            
        logger.info(f"Using Gemini API Key: {api_key[:5]}...{api_key[-4:]}")
        
        # Configure Gemini
        genai.configure(api_key=api_key)
        
        # Create model instance
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        # Generate content with safety settings
        safety_settings = [
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_MEDIUM_AND_ABOVE"
            }
        ]
        
        # Generate response
        response = model.generate_content(
            text,
            safety_settings=safety_settings,
            generation_config={
                "temperature": 0.1,
                "top_p": 0.8,
                "top_k": 40,
                "max_output_tokens": 2048,
            }
        )
        
        if response and hasattr(response, 'text'):
            logger.info("Gemini API call successful")
            return response.text
        else:
            logger.error("Gemini API returned empty or invalid response")
            return None
            
    except Exception as e:
        logger.error(f"Error during Gemini extraction: {str(e)}")
        import traceback
        logger.error(f"Full traceback: {traceback.format_exc()}")
        return None

def transcribe_audio_with_assemblyai(audio_file):
    try:
        api_key = current_app.config.get('ASSEMBLYAI_API_KEY')
        
        if not api_key:
            logger.error("ASSEMBLYAI_API_KEY not found in configuration")
            return None
            
        logger.info(f"Using AssemblyAI API Key: {api_key[:5]}...{api_key[-4:]}")
        logger.info(f"Processing audio file: {audio_file.filename}")
        
        # Configure AssemblyAI
        aai.settings.api_key = api_key
        transcriber = aai.Transcriber()
        
        # Transcribe the audio file
        logger.info("Starting audio transcription...")
        transcript = transcriber.transcribe(audio_file)
        
        if transcript and hasattr(transcript, 'text'):
            logger.info(f"AssemblyAI transcription successful: {len(transcript.text)} characters")
            return transcript.text
        else:
            logger.error("AssemblyAI returned empty or invalid transcript")
            return None
            
    except aai.APIError as e:
        logger.error(f"AssemblyAI API Error: {str(e)}")
        return None
    except Exception as e:
        logger.error(f"Error during AssemblyAI transcription: {str(e)}")
        import traceback
        logger.error(f"Full traceback: {traceback.format_exc()}")
        return None
