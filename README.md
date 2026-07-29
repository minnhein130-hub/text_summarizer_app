# Text Summarizer and Auto Tag Generator

A production-quality NLP application that generates concise summaries and automatic tags/keywords from long text documents.

## Features (Planned)

- Abstractive and extractive summarization
- Automatic tag generation (KeyBERT, YAKE, RAKE)
- PDF and DOCX upload support
- Summary history with search
- Confidence scores and model comparison
- REST API with responsive React UI

## Tech Stack

- **Backend:** Python, FastAPI, PyTorch, Hugging Face Transformers, scikit-learn, SQLite
- **Frontend:** React (Vite)
- **Evaluation:** ROUGE, BLEU, inference time, memory usage

## Project Structure

```
backend/     FastAPI application (Clean Architecture)
frontend/    React SPA
notebooks/   Model comparison experiments
dataset/     Sample documents for evaluation
docs/        Architecture and API documentation
```

## Development

This project is built incrementally, one step at a time. See `docs/architecture.md` for design details.

## License

TBD
