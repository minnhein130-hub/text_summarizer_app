# API Documentation

This document provides a concise overview of the REST API included in the Text Summarizer and Auto Tag Generator project.

## Summary Endpoint
- Method: POST
- Path: /api/summarize/abstractive
- Description: Generates an abstractive summary for the supplied text.

## Tag Generation Endpoint
- Method: POST
- Path: /api/tags/generate
- Description: Extracts keywords using the selected backend: KeyBERT, YAKE, or RAKE.

## Document Parsing Endpoint
- Method: POST
- Path: /api/document/parse
- Description: Parses uploaded TXT, PDF, or DOCX files and returns extracted text.

## Document Processing Endpoint
- Method: POST
- Path: /api/process-document
- Description: Processes uploaded documents by extracting text, generating a summary, and creating tags.

## Interactive API Docs
FastAPI automatically provides interactive documentation at:
- Swagger UI: /docs
- ReDoc: /redoc
