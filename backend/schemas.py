from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

class ApplicationCreate(BaseModel):
    company: str
    position: str

    status: str = "Submitted"

    location: Optional[str] = None
    work_type: Optional[str] = None

    job_url: Optional[str] = None
    portal_url: Optional[str] = None

    notes: Optional[str] = None

    date_applied: date = Field(default_factory=date.today)

class ApplicationResponse(ApplicationCreate):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)