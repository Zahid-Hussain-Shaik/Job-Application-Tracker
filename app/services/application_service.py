from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.job_application import ApplicationStatus
from app.repositories.application_repository import ApplicationRepository, SortField, SortOrder
from app.schemas.job_application import (
    JobApplicationCreate,
    JobApplicationUpdate,
    PaginatedApplications,
)


class ApplicationService:
    def __init__(self, db: Session):
        self.applications = ApplicationRepository(db)

    def create(self, user_id: int, payload: JobApplicationCreate):
        return self.applications.create(user_id, payload)

    def list(
        self,
        *,
        user_id: int,
        page: int,
        size: int,
        search: str | None,
        status_filter: ApplicationStatus | None,
        sort_by: SortField,
        sort_order: SortOrder,
    ) -> PaginatedApplications:
        items, total, pages = self.applications.list(
            user_id=user_id,
            page=page,
            size=size,
            search=search,
            status=status_filter,
            sort_by=sort_by,
            sort_order=sort_order,
        )
        return PaginatedApplications(items=items, total=total, page=page, size=size, pages=pages)

    def get(self, user_id: int, application_id: int):
        application = self.applications.get_for_user(user_id, application_id)
        if not application:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Application not found"
            )
        return application

    def update(self, user_id: int, application_id: int, payload: JobApplicationUpdate):
        application = self.get(user_id, application_id)
        return self.applications.update(application, payload)

    def delete(self, user_id: int, application_id: int) -> None:
        application = self.get(user_id, application_id)
        self.applications.delete(application)
