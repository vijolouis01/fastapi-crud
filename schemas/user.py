"""Pydantic schemas for user requests and responses."""

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    """Schema for creating or updating a user."""

    name: str = Field(min_length=1, max_length=100, description="User's full name")
    email: EmailStr = Field(description="User's email address")


class UserResponse(BaseModel):
    """Schema for user API responses."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(description="User's unique identifier")
    name: str = Field(description="User's full name")
    email: EmailStr = Field(description="User's email address")
