"""Schemas forked from https://github.com/rudramercedesbgs-debug/navodaya-scholar-api."""
from datetime import datetime
from pydantic import BaseModel, Field

class ScholarSchema(BaseModel):
    name: str = Field(..., max_length=255)
    description: str = Field(..., max_length=255)

class ScholarDB(ScholarSchema):
    id: int
    created_date: datetime | None = None
