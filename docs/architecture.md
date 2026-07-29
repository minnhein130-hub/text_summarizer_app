# Architecture

Documentation for the Text Summarizer and Auto Tag Generator project architecture.

> To be expanded during development (Step 16).

## Overview

Clean Architecture with a modular monolith backend:

- **API layer** — FastAPI routes and Pydantic schemas
- **Service layer** — Business logic (summarization, tagging, evaluation)
- **Core layer** — Configuration, protocols, exceptions, logging
- **Infrastructure layer** — ML models, parsers, database adapters

See the approved architecture design in the project README and development plan.
