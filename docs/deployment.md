# Deployment Guide

## Backend deployment

### Render
1. Create a new Web Service for the backend.
2. Set the build command to:
   ```bash
   pip install -r requirements.txt
   ```
3. Set the start command to:
   ```bash
   uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT
   ```
4. Configure the following environment variables:
   - APP_NAME=text-summarizer-api
   - API_PREFIX=/api
   - DEBUG=false
   - ALLOWED_CORS_ORIGINS=https://your-frontend-domain.com

### Railway (optional)
1. Create a new service from the repository.
2. Use Python as the runtime.
3. Set the start command:
   ```bash
   uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT
   ```
4. Add the same backend environment variables as above.

## Frontend deployment

### Vercel
1. Import the frontend folder into Vercel.
2. Set the build command:
   ```bash
   npm run build
   ```
3. Set the output directory:
   ```bash
   dist
   ```
4. Configure the environment variable:
   - VITE_API_BASE_URL=https://your-backend-domain.com

### Netlify (optional)
1. Import the frontend folder into Netlify.
2. Set the build command:
   ```bash
   npm run build
   ```
3. Set the publish directory:
   ```bash
   dist
   ```
4. Configure the environment variable:
   - VITE_API_BASE_URL=https://your-backend-domain.com

## Deployment verification checklist
- Frontend loads successfully.
- Backend starts and responds on the health endpoint.
- Extractive summarization works.
- Abstractive summarization works.
- Tag generation works for KeyBERT, YAKE, and RAKE.
- Document upload works for TXT, PDF, and DOCX files.
- API communication between frontend and backend works correctly.
