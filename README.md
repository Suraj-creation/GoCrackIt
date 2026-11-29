<p align="center">
  <img src="docs/readme/project-art.webp" alt="Tool extracting structured fields from a document and audio strip" width="220">
</p>

<h1 align="center">GoCrackIT Information Extraction</h1>

<p align="center"><strong>Turn documents and recordings into fields that can be reviewed and used by a downstream application.</strong></p>

A Flask proof of concept for extracting structured information from plain text, PDFs, Word documents, images, and audio. The application separates input handling from provider-specific processing, using document parsers, OCR, AssemblyAI transcription, and Gemini-assisted structuring.

## How the pipeline works

The [extractor blueprint](app/extractor/routes.py) accepts the request and passes the content to the [service layer](app/services_blueprint/routes.py). That layer selects the parser or transcription service and processes the recovered text. The [application entry point](app/run.py) starts the browser interface and API.

## Run locally

Install Python 3.8 or later and follow the [setup guide](app/SETUP_GUIDE.md) for environment variables and the system Tesseract dependency. Gemini and AssemblyAI features require the corresponding provider configuration.

```sh
cd app
python -m pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000`. Use sample files for API checks.

## Author

**Repository maintainer** [Suraj Kumar](https://github.com/Suraj-creation). See the [GoCrackIT proofs-of-concept repository](https://github.com/Gocrackit1/POCs) for project context.
