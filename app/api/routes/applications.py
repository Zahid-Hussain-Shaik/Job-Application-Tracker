from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.job_application import ApplicationStatus
from app.models.user import User
from app.repositories.application_repository import SortField, SortOrder
from app.schemas.job_application import (
    JobApplicationCreate,
    JobApplicationRead,
    JobApplicationUpdate,
    PaginatedApplications,
)
from app.services.application_service import ApplicationService

router = APIRouter(prefix="/applications", tags=["Applications"])


@router.post("", response_model=JobApplicationRead, status_code=status.HTTP_201_CREATED)
def create_application(
    payload: JobApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ApplicationService(db).create(current_user.id, payload)


@router.get("", response_model=PaginatedApplications)
def list_applications(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None, max_length=160),
    status_filter: ApplicationStatus | None = Query(default=None, alias="status"),
    sort_by: SortField = "applied_date",
    sort_order: SortOrder = "desc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ApplicationService(db).list(
        user_id=current_user.id,
        page=page,
        size=size,
        search=search,
        status_filter=status_filter,
        sort_by=sort_by,
        sort_order=sort_order,
    )


@router.get("/{application_id}", response_model=JobApplicationRead)
def get_application(
    application_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ApplicationService(db).get(current_user.id, application_id)


@router.patch("/{application_id}", response_model=JobApplicationRead)
def update_application(
    application_id: int,
    payload: JobApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ApplicationService(db).update(current_user.id, application_id, payload)


@router.delete("/{application_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_application(
    application_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    ApplicationService(db).delete(current_user.id, application_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
