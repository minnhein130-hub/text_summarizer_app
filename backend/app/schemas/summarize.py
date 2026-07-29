"""Summarization request and response schemas."""

from pydantic import BaseModel, Field


class AbstractiveSummarizeRequest(BaseModel):
    """Request body for abstractive summarization."""

    text: str = Field(..., min_length=1, description="Input text to summarize")


class AbstractiveSummarizeResponse(BaseModel):
    """Response payload for abstractive summarization."""

    summary: str
