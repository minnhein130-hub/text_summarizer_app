"""Schemas for document parsing endpoints."""

from pydantic import BaseModel


class ParseDocumentRequest(BaseModel):
    """Request schema for document parsing."""

    filename: str


class ParseDocumentResponse(BaseModel):
    """Response schema for parsed document content."""

    filename: str
    content: str
