from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


# -----------------------------
# Base Schema (shared fields)
# -----------------------------
class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    author: str = Field(..., min_length=1, max_length=255)
    category: Optional[str] = Field(None, max_length=100)
    year: int

    # Validate year
    @field_validator("year")
    def validate_year(cls, value):
        current_year = datetime.now().year
        if value <= 0:
            raise ValueError("Year must be greater than 0")
        if value > current_year:
            raise ValueError("Year cannot be in the future")
        return value


# -----------------------------
# Create Schema
# -----------------------------
class BookCreate(BookBase):
    pass


# -----------------------------
# Update Schema (Partial Update)
# -----------------------------
class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    author: Optional[str] = Field(None, min_length=1, max_length=255)
    year: Optional[int]

    @field_validator("year")
    def validate_year(cls, value):
        if value is None:
            return value
        current_year = datetime.now().year
        if value <= 0:
            raise ValueError("Year must be greater than 0")
        if value > current_year:
            raise ValueError("Year cannot be in the future")
        return value


# -----------------------------
# Response Schema
# -----------------------------
class BookResponse(BookBase):
    id: int
    available: bool

    class Config:
        model_config = {
            "from_attributes": True
            }