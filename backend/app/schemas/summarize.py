"""Summarization request and response schemas."""

from typing import Literal

from pydantic import BaseModel, Field

SummaryLength = Literal["short", "medium", "long"]


class AbstractiveSummarizeRequest(BaseModel):
    """Request body for abstractive summarization."""

    text: str = Field(..., min_length=1, description="Input text to summarize")
    summary_length: SummaryLength = Field(
        default="medium",
        description="Desired summary length: short, medium, or long",
    )


class AbstractiveSummarizeResponse(BaseModel):
    """Response payload for abstractive summarization."""

    summary: str
