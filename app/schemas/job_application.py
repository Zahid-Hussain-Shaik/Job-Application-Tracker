from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, Field, HttpUrl

from app.models.job_application import ApplicationStatus


class JobApplicationBase(BaseModel):
    company_name: str = Field(min_length=1, max_length=160)
    role: str = Field(min_length=1, max_length=160)
    job_link: HttpUrl | None = None
    location: str | None = Field(default=None, max_length=160)
    salary: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)
    status: ApplicationStatus = ApplicationStatus.applied
    notes: str | None = None
    applied_date: date
    follow_up_date: date | None = None


class JobApplicationCreate(JobApplicationBase):
    pass


class JobApplicationUpdate(BaseModel):
    company_name: str | None = Field(default=None, min_length=1, max_length=160)
    role: str | None = Field(default=None, min_length=1, max_length=160)
    job_link: HttpUrl | None = None
    location: str | None = Field(default=None, max_length=160)
    salary: Decimal | None = Field(default=None, ge=0, max_digits=12, decimal_places=2)
    status: ApplicationStatus | None = None
    notes: str | None = None
    applied_date: date | None = None
    follow_up_date: date | None = None


class JobApplicationRead(JobApplicationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedApplications(BaseModel):
    items: list[JobApplicationRead]
    total: int
    page: int
    size: int
    pages: int

