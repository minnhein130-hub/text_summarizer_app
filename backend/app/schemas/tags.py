"""Tag generation request and response schemas."""

from typing import Any

from pydantic import BaseModel, Field


class GenerateTagsRequest(BaseModel):
    """Request body for generating tags."""

    text: str = Field(..., min_length=1, description="Input text for keyword extraction")
    backend: str = Field(default="keybert", description="Keyword extraction backend")
    top_n: int = Field(default=5, ge=1, description="Number of tags to return")


class GenerateTagsResponse(BaseModel):
    """Response payload for keyword extraction."""

    tags: list[list[Any]]
