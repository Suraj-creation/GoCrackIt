# Information Extraction API

This is a Flask-based information extraction platform that uses Google's Gemini AI for intelligent data parsing and AssemblyAI for audio transcription. It can process various input formats—including text, documents, images, and audio—and returns structured, editable JSON data.

## Features

-   **Multi-format Input**: Process information from various sources:
    -   **Text**: Directly paste resume text or other content.
    -   **Documents**: Upload PDF and DOCX files.
    -   **Images**: Extract text from PNG, JPG, and JPEG files using OCR.
    -   **Audio**: Record audio in real-time or upload existing audio files (WAV, MP3, etc.).
-   **AI-Powered Extraction**: Leverages **Google's Gemini 1.5 Flash model** for fast and intelligent information parsing, ensuring high-quality, structured data output.
-   **Real-time Audio Transcription**: Integrates with **AssemblyAI** to provide accurate transcriptions of spoken content, which are then fed into the extraction pipeline.
-   **Structured & Predictable Output**: Returns a consistent JSON object with clearly defined schemas for personal information, work experience, and education.
-   **Interactive UI**:
    -   **Asynchronous Processing**: The interface remains responsive while the backend processes data, showing clear loading states.
    -   **Dynamic Results Display**: Extracted data is dynamically rendered in a clean, organized review area.
    -   **Inline Editing**: Allows for quick corrections and edits directly in the browser.
-   **Robust & Testable**:
    -   **Health Checks**: Includes a `/health` endpoint to monitor the status of the server and its API connections.
    -   **API Test Endpoints**: Provides dedicated routes (`/test-gemini`, `/test-assemblyai`) to simplify debugging and connectivity testing.
    -   **Comprehensive Error Handling**: Delivers clear feedback to the user for common issues like missing API keys or unsupported file types.

## How It Works: Architecture Overview

The application is built with a modern web stack, separating backend logic from the frontend interface.

1.  **Frontend**: A single-page interface built with **HTML**, **Bootstrap 5**, and vanilla **JavaScript**. It handles all user interactions, including text input, file uploads, and real-time audio recording. It communicates with the backend via asynchronous `fetch` API calls.

2.  **Backend (Flask)**: A Python-based backend that serves the frontend and exposes a RESTful API.
    *   **Application Server**: The core is a **Flask** application organized into blueprints for modularity (`main`, `extractor`, `services`).
    *   **API Endpoints**: It provides endpoints for health checks, API testing, and the main `/extract/` endpoint for processing data.

3.  **Data Processing Pipeline**:
    *   **Input Handling**: The `/extract/` endpoint accepts multi-part form data containing text, a file, or an audio blob.
    *   **Text Extraction**: For files, it uses libraries like **PyPDF2** (for PDFs), **python-docx** (for DOCX), and **Pytesseract** (for images) to extract raw text.
    *   **Audio Transcription**: For audio, it sends the data to the **AssemblyAI** API to get a transcription.
    *   **AI-Powered Extraction**: The final text content is sent to the **Google Gemini AI** with a carefully crafted prompt, instructing it to return a structured JSON object containing the desired information.
    *   **Response**: The structured JSON is relayed back to the frontend for display.

## Setup

### Prerequisites

1.  **Python 3.8+** installed on your system.
2.  **Tesseract OCR**: Required for extracting text from images. Follow the [installation guide](https://tesseract-ocr.github.io/tessdoc/Installation.html) for your operating system.
3.  **API Keys** for the required services.

### Step 1: Clone and Install

```bash
git clone https://github.com/Gocrackit1/POCs.git
cd POCs/extract_pdf_info_poc/app
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables

Create a `.env` file in the `app` directory and add the following variables:

```env
# Flask Secret Key (generate a secure random key)
SECRET_KEY='your-secure-secret-key-here'

# Google Gemini AI API Key (REQUIRED)
GEMINI_API_KEY='your-gemini-api-key-here'

# AssemblyAI API Key (Optional - for audio transcription)
ASSEMBLYAI_API_KEY='your-assemblyai-api-key-here'
```

### Step 3: Run the Application

```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`.

## Environment Variables

The application uses a `.env` file to manage sensitive information and configuration settings.

### `SECRET_KEY`

-   **Purpose**: This is a secret key used by Flask to secure session data. It's crucial for protecting the application against Cross-Site Request Forgery (CSRF) attacks.
-   **Importance**: **Critical**. Without a secret key, your application's sessions are not secure.
-   **How to get it**: You should generate a long, random string of characters. You can use Python to generate one:
    ```python
    import secrets
    secrets.token_hex(24)
    ```

### `GEMINI_API_KEY`

-   **Purpose**: This key is required to authenticate with the Google Gemini AI API, which performs the core information extraction from the provided text.
-   **Importance**: **Required**. The application cannot extract information without this key.
-   **How to get it**:
    1.  Go to the [Google AI for Developers](https://makersuite.google.com/app/apikey) website.
    2.  Sign in with your Google account.
    3.  Click on "Create API key" to generate a new key.
    4.  Copy the key and paste it into your `.env` file.

### `ASSEMBLYAI_API_KEY`

-   **Purpose**: This key is used to access the AssemblyAI API for audio transcription. It's only needed if you want to use the audio input feature (either by recording or uploading an audio file).
-   **Importance**: **Optional**. The application will function without it, but audio processing will be disabled.
-   **How to get it**:
    1.  Sign up for an account on the [AssemblyAI website](https://www.assemblyai.com/).
    2.  Navigate to your dashboard.
    3.  Your API key will be available on the main dashboard page.
    4.  Copy the key and paste it into your `.env` file.

## API Endpoints

| Endpoint         | Method | Purpose                               |
| ---------------- | ------ | ------------------------------------- |
| `/`              | GET    | Main UI interface                     |
| `/health`        | GET    | Health check with API status          |
| `/test-gemini`   | GET    | Test Gemini API connectivity          |
| `/test-assemblyai`| GET    | Test AssemblyAI API connectivity      |
| `/test-page`     | GET    | Audio functionality test page         |
| `/extract/`      | POST   | Extract information from input        |

## Troubleshooting

### "Gemini extraction failed" Error

1.  **Check API Key**: Ensure your `GEMINI_API_KEY` is correctly set in the `.env` file.
2.  **Verify API Key**: Make sure the API key is valid and has sufficient quota.
3.  **Test Connectivity**: Visit the `/test-gemini` endpoint to verify API connectivity.
4.  **Check Logs**: Look at the console output for detailed error messages.
5.  **Network Issues**: Ensure you have a stable internet connection.

### Audio Transcription Issues

1.  **AssemblyAI API Key**: Ensure `ASSEMBLYAI_API_KEY` is configured in your `.env` file.
2.  **Audio Format**: Check that your audio file is in a supported format (WAV, MP3, M4A, etc.).
3.  **File Size**: Ensure the audio file is not too large (recommended < 25MB).
4.  **Audio Quality**: Use clear audio with minimal background noise.
5.  **Test Page**: Visit the `/test-page` to test audio functionality step by step.

## Support

For detailed setup instructions and troubleshooting, see `SETUP_GUIDE.md`.

If you continue to experience issues, check the console logs for detailed error messages and ensure all API keys are properly configured.
