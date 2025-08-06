# Setup Guide for GoCrackIT Information Extraction Platform

## Prerequisites

1. **Python 3.8+** installed on your system
2. **API Keys** for the required services

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Configure API Keys

Create a `.env` file in the root directory with the following content:

```env
# Flask Secret Key (generate a secure random key)
SECRET_KEY='your-secure-secret-key-here'

# Google Gemini AI API Key
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY='your-gemini-api-key-here'

# AssemblyAI API Key (for audio transcription)
# Get your API key from: https://www.assemblyai.com/
ASSEMBLYAI_API_KEY='your-assemblyai-api-key-here'
```

### Getting API Keys

#### Google Gemini AI
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key to your `.env` file

#### AssemblyAI (Optional - for audio transcription)
1. Go to [AssemblyAI](https://www.assemblyai.com/)
2. Sign up for a free account
3. Navigate to your API key in the dashboard
4. Copy the key to your `.env` file

## Step 3: Run the Application

```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`

## Troubleshooting

### "Gemini extraction failed" Error

1. **Check API Key**: Ensure your `GEMINI_API_KEY` is correctly set in the `.env` file
2. **Verify API Key**: Make sure the API key is valid and has sufficient quota
3. **Check Logs**: Look at the console output for detailed error messages
4. **Network Issues**: Ensure you have a stable internet connection

### "Failed to extract text from file" Error

1. **File Format**: Ensure the file is in a supported format (PDF, DOCX, PNG, JPG, JPEG)
2. **File Size**: Check if the file is not corrupted or too large
3. **Permissions**: Ensure the application has read access to the file

### Common Issues

- **Missing .env file**: Create the `.env` file in the root directory
- **Invalid API keys**: Double-check your API keys for typos
- **Quota exceeded**: Check your API usage limits in the respective dashboards

## Testing the Application

1. **Text Input**: Paste resume text directly into the input field
2. **File Upload**: Upload a PDF, DOCX, or image file
3. **Audio Recording**: Record or upload an audio file (requires AssemblyAI key)

## Support

If you continue to experience issues, check the console logs for detailed error messages and ensure all API keys are properly configured. 