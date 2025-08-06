# GoCrackIT Information Extraction Platform

[![Build Status](https://img.shields.io/badge/build-passing-brightgreen)](https://github.com/Gocrackit1/POCs)
[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask Version](https://img.shields.io/badge/flask-2.x-orange.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)

## Overview

This is a sophisticated, Flask-based information extraction platform that leverages the power of Google's Gemini AI and AssemblyAI to parse and structure data from a variety of sources, including text, documents, and audio recordings. The platform is designed to be a robust and scalable solution for developers who need to extract structured information from unstructured data.

## Table of Contents

- [Features](#features)
- [Architecture Overview](#architecture-overview)
- [Technical Deep Dive](#technical-deep-dive)
- [File Structure](#file-structure)
- [Setup and Installation](#setup-and-installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [API Usage Examples](#api-usage-examples)
- [How It Works](#how-it-works)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)
- [Support](#support)

## Features

- **Multi-format Input**: Process information from various formats:
  - Plain text pasted directly into the application.
  - Documents: `.pdf`, `.docx`.
  - Images: `.png`, `.jpg`, `.jpeg` (uses Tesseract OCR).
  - Audio: Real-time recording or file upload (uses AssemblyAI for transcription).
- **AI-Powered Extraction**: Utilizes Google's Gemini AI for intelligent and context-aware information extraction.
- **Structured Data Output**: Consistently returns data in a clean, structured JSON format, including personal information, work experience, and education history.
- **Interactive UI**: A user-friendly web interface for uploading inputs and viewing results.
- **Health Checks**: Endpoints to verify the status of the server and its connection to external APIs.

## Architecture Overview

The application follows a standard client-server architecture:

- **Frontend**: A single-page application built with HTML, CSS, and vanilla JavaScript. It handles user input and displays the extracted data.
- **Backend**: A Flask web server that exposes a RESTful API. It handles file processing, interacts with external AI services, and serves the frontend.
- **External Services**:
  - **Google Gemini AI**: For the core information extraction.
  - **AssemblyAI**: For audio transcription.
  - **Tesseract OCR**: For extracting text from images.

```
+-----------------+      +---------------------+      +------------------------+
|   Web Browser   |----->|    Flask Backend    |----->|   Google Gemini AI     |
| (HTML/CSS/JS)   |      | (Python/Flask)      |      +------------------------+
+-----------------+      +---------------------+      +------------------------+
                         |                     |----->|   AssemblyAI           |
                         +---------------------+      +------------------------+
                         |                     |----->|   Tesseract OCR        |
                         +---------------------+      +------------------------+
```

## Technical Deep Dive

The application is built around a modular and extensible architecture using Flask Blueprints. This allows for a clean separation of concerns and makes it easy to add new features and functionality.

- **Flask Blueprints**: The application is divided into three main blueprints:
  - `main`: Handles the main application routes, such as the home page and health checks.
  - `extractor`: Contains the core extraction logic, including the `/extract` API endpoint.
  - `services_blueprint`: Provides helper functions for file processing and interacting with external APIs.
- **Dependency Management**: The application uses a `requirements.txt` file to manage its Python dependencies. This ensures that the application can be easily deployed and run in a consistent environment.
- **Configuration**: The application uses a `.env` file to manage its configuration settings. This allows for a clean separation of configuration from code and makes it easy to manage different environments (e.g., development, production).
- **Error Handling**: The application includes robust error handling to gracefully handle unexpected errors and provide meaningful feedback to the user.

## File Structure

Here is a breakdown of the key files and directories in the project:

```
.
├── .env
├── README.md
├── SETUP_GUIDE.md
├── application.py
├── config.py
├── requirements.txt
├── run.py
├── extractor
│   ├── __init__.py
│   └── routes.py
├── main
│   ├── __init__.py
│   └── routes.py
├── services_blueprint
│   ├── __init__.py
│   └── routes.py
├── static
│   ├── css
│   │   └── main.css
│   └── js
│       └── main.js
└── templates
    ├── base.html
    ├── index.html
    └── test.html
```

### File Descriptions

- **`.env`**: Stores environment variables, such as API keys and secret keys. This file is not committed to version control.
- **`application.py`**: The Flask application factory. This file creates and configures the Flask application, including registering the blueprints.
- **`config.py`**: Defines the configuration class for the application. It loads configuration settings from the `.env` file and provides a centralized location for managing configuration.
- **`requirements.txt`**: Lists the Python dependencies for the application.
- **`run.py`**: The main entry point for running the application. It creates the Flask application and starts the development server.
- **`extractor/__init__.py`**: Initializes the `extractor` blueprint.
- **`extractor/routes.py`**: Defines the `/extract` API endpoint, which handles the core information extraction logic.
- **`main/__init__.py`**: Initializes the `main` blueprint.
- **`main/routes.py`**: Defines the routes for the main application, such as the home page and health checks.
- **`services_blueprint/__init__.py`**: Initializes the `services_blueprint` blueprint.
- **`services_blueprint/routes.py`**: Contains helper functions for file processing and interacting with external APIs, such as Google Gemini and AssemblyAI.
- **`static/css/main.css`**: Contains the custom CSS for the application.
- **`static/js/main.js`**: Contains the frontend JavaScript logic for handling user input, making API requests, and displaying the extracted data.
- **`templates/base.html`**: The base HTML template for the application. It includes the header, footer, and other common elements.
- **`templates/index.html`**: The main HTML template for the application. It includes the user input form and the results display area.

## Setup and Installation

### Prerequisites

1.  **Python 3.8+**
2.  **Tesseract OCR**: You must have Tesseract installed on your system. You can find installation instructions [here](https://github.com/tesseract-ocr/tesseract#installing-tesseract).

### Steps

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Gocrackit1/POCs.git
    cd POCs/extract_pdf_info_poc/app
    ```

2.  **Create a virtual environment and install dependencies**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file in the `app` directory.
2.  Add the following environment variables to the `.env` file:

    ```env
    # Flask Secret Key (generate a secure random key)
    SECRET_KEY='your-secure-secret-key-here'

    # Google Gemini AI API Key (REQUIRED)
    # Get your API key from: https://makersuite.google.com/app/apikey
    GEMINI_API_KEY='your-gemini-api-key-here'

    # AssemblyAI API Key (Optional - for audio transcription)
    # Get your API key from: https://www.assemblyai.com/
    ASSEMBLYAI_API_KEY='your-assemblyai-api-key-here'
    ```

## Running the Application

To run the application in debug mode, use the following command:

```bash
python run.py
```

The application will be available at `http://127.0.0.1:5000`.

For production, it is recommended to use a WSGI server like Gunicorn or Waitress.

## API Endpoints

| Endpoint      | Method | Description                                                                 |
|---------------|--------|-----------------------------------------------------------------------------|
| `/`           | GET    | Renders the main user interface.                                            |
| `/health`     | GET    | Health check endpoint. Returns the status of the server and API keys.       |
| `/test-gemini`| GET    | Tests the connection to the Gemini API.                                     |
| `/extract/`   | POST   | The core endpoint for extracting information. Accepts `multipart/form-data` with a `file`, `text`, or `audio` field. |

## API Usage Examples

### Extract from a PDF file

```bash
curl -X POST -F "file=@/path/to/your/document.pdf" http://127.0.0.1:5000/extract/
```

### Extract from a text string

```bash
curl -X POST -F "text=Your text string here" http://127.0.0.1:5000/extract/
```

### Extract from an audio file

```bash
curl -X POST -F "audio=@/path/to/your/audio.wav" http://127.0.0.1:5000/extract/
```

## How It Works

1.  **User Input**: The user provides input through the web interface by pasting text, uploading a file, or recording audio.
2.  **API Request**: The frontend sends a `POST` request to the `/extract/` endpoint with the input data.
3.  **Text Extraction**: The backend determines the input type and extracts the raw text:
    -   For files (`.pdf`, `.docx`, images), it uses the appropriate library to extract the text content.
    -   For audio, it sends the data to AssemblyAI for transcription.
    -   For plain text, it uses the text directly.
4.  **AI Processing**: The extracted text is sent to the Google Gemini API with a detailed prompt asking for specific information.
5.  **JSON Response**: The backend receives the structured data from Gemini, formats it as a JSON object, and sends it back to the frontend.
6.  **Display Results**: The frontend parses the JSON response and displays the extracted information in the "Review Area" on the web page.

## Troubleshooting

### "Gemini extraction failed" Error

1.  **Check API Key**: Ensure your `GEMINI_API_KEY` is correctly set in the `.env` file.
2.  **Verify API Key**: Make sure the API key is valid and has not expired.
3.  **Test Connectivity**: Visit the `/test-gemini` endpoint to verify the API connection.
4.  **Check Logs**: Look at the console output for detailed error messages from the server.

## Future Improvements

-   **Asynchronous Task Processing**: Implement a task queue (e.g., Celery with Redis) to handle long-running extraction tasks in the background, preventing HTTP timeouts.
-   **Real-time Updates**: Use WebSockets or Server-Sent Events (SSE) to provide real-time progress updates to the client.
-   **Enhanced Frontend**: Migrate the frontend to a modern JavaScript framework like React or Vue.js for better state management and component structure.
-   **Automated Testing**: Add a comprehensive test suite with `pytest` to ensure code quality and prevent regressions.
-   **Containerization**: Dockerize the application for easier deployment and environment consistency.

## Support

For detailed setup instructions, see `SETUP_GUIDE.md`. If you encounter issues, please check the console logs for detailed error messages.
