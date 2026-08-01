# Text Summarizer and Auto Tag Generator

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18-61DAFB)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6)](https://www.typescriptlang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Demo](#demo)
- [Deployment](#deployment)
- [Testing](#testing)
- [Future Work](#future-work)
- [Acknowledgements](#acknowledgements)
- [Author](#author)

## Overview
This project is a full-stack natural language processing application that helps users summarize long documents and extract relevant keywords from text. It combines a FastAPI backend with a responsive React and TypeScript frontend to provide a modern, user-friendly workflow for text analysis.

## Features
- Extractive summarization
- Abstractive summarization
- Keyword extraction with KeyBERT, YAKE, and RAKE
- Document upload for TXT, PDF, and DOCX files
- Document processing pipeline for text extraction, summarization, and tagging
- Responsive React frontend
- REST API with FastAPI

## Architecture
A modular architecture separates the API, services, infrastructure, and frontend layers for maintainability and future extension.

> Architecture diagram placeholder: add a Mermaid or image diagram here for a professional portfolio presentation.

## Installation

Frontend
- React
- TypeScript
- Vite
- Axios

Backend
- FastAPI
- Python
- Transformers
- Sumy
- KeyBERT
- YAKE
- RAKE
- PyMuPDF
- python-docx

Testing
- Pytest
- Vitest

## Project Structure

```text
backend/
  app/
    api/
    core/
    database/
    infrastructure/
    schemas/
    services/
    utils/
  tests/
frontend/
  src/
    api/
    components/
    pages/
notebooks/
dataset/
docs/
```

## Installation

### Backend setup
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the backend server:
   ```bash
   uvicorn backend.app.main:app --reload
   ```

### Frontend setup
1. Navigate to the frontend folder.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

### Running both servers
- Backend: http://localhost:8000
- Frontend: http://localhost:5173

## Usage

### API Endpoints
- Summarization: POST /api/summarize/abstractive
- Tag generation: POST /api/tags/generate
- Document parsing: POST /api/document/parse
- Document processing: POST /api/process-document

## Screenshots

### Home page
Placeholder for a screenshot of the home interface.

### Summarization page
Placeholder for a screenshot of the summarization page.

### Tag generation page
Placeholder for a screenshot of the tag generation page.

### Document processing page
Placeholder for a screenshot of the document upload and processing workflow.

### Swagger UI
Placeholder for a screenshot of the FastAPI Swagger documentation.

## Demo
A step-by-step demo guide is available in [docs/demo.md](docs/demo.md).

## Live Demo
Placeholder for a live deployment URL once the application is hosted.

## Deployment
Deployment instructions are available in [docs/deployment.md](docs/deployment.md).

## Environment Variables

### Frontend
- VITE_API_BASE_URL: Base URL for the FastAPI backend.

### Backend
- APP_NAME: Application name.
- API_PREFIX: API route prefix.
- DEBUG: Enables debug mode.
- ALLOWED_CORS_ORIGINS: Comma-separated list of allowed frontend origins.

## Production Notes
- Use environment variables for all deployment-specific configuration.
- Ensure the backend allows the deployed frontend origin through CORS.
- Set the frontend API base URL to the deployed backend URL.

## Testing
Run the following commands:

```bash
pytest
npm test
npm run build
```

## Future Work
- User authentication
- History of summaries
- Export to PDF
- Multiple languages
- Docker deployment
- Cloud deployment

## Acknowledgements
Special thanks to the open-source communities behind FastAPI, React, Transformers, KeyBERT, YAKE, RAKE, and the supporting NLP libraries used in this project.

## Author
Developed as a university final-year project and GitHub portfolio project.

## License
MIT
