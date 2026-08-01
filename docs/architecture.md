# Architecture

This project follows a modular architecture designed to keep the backend maintainable while supporting a responsive frontend experience.

## Overview
The application is organized into a clear separation of concerns:

- API layer — FastAPI routes and request/response schemas
- Service layer — Summarization, tagging, document processing, and preprocessing logic
- Core layer — Configuration, exceptions, logging, and shared protocols
- Infrastructure layer — ML-based summarizers, document parsers, and tagging backends

## Backend Structure
- backend/app/api — API routes
- backend/app/services — Business logic implementation
- backend/app/schemas — Pydantic models
- backend/app/infrastructure — Model integrations and parsers
- backend/app/core — Shared application configuration and utilities

## Frontend Structure
- frontend/src/api — API client integration
- frontend/src/components — Shared UI components
- frontend/src/pages — Page-level views for summarization, tags, and document processing

## Design Goals
- Keep the API easy to test and extend
- Decouple ML features from the user interface
- Support multiple summarization and tagging backends
- Provide a simple deployment path for future enhancements
