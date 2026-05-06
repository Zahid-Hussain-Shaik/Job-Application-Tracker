from __future__ import annotations

from math import ceil
from typing import Literal

from sqlalchemy import Select, and_, asc, desc, func, or_, select
from sqlalchemy.orm import Session

from app.models.job_application import ApplicationStatus, JobApplication
from app.schemas.job_application import JobApplicationCreate, JobApplicationUpdate

SortField = Literal[
    "company_name", "role", "status", "applied_date", "follow_up_date", "created_at"
]
SortOrder = Literal["asc", "desc"]


class ApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user_id: int, payload: JobApplicationCreate) -> JobApplication:
        data = payload.model_dump()
        if data.get("job_link") is not None:
            data["job_link"] = str(data["job_link"])
        application = JobApplication(user_id=user_id, **data)
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return application

    def get_for_user(self, user_id: int, application_id: int) -> JobApplication | None:
        return self.db.scalar(
            select(JobApplication).where(
                and_(JobApplication.user_id == user_id, JobApplication.id == application_id)
            )
        )

    def list(
        self,
        *,
        user_id: int,
        page: int,
        size: int,
        search: str | None,
        status: ApplicationStatus | None,
        sort_by: SortField,
        sort_order: SortOrder,
    ) -> tuple[list[JobApplication], int, int]:
        query = select(JobApplication).where(JobApplication.user_id == user_id)
        query = self._apply_filters(query, search=search, status=status)

        total = self.db.scalar(select(func.count()).select_from(query.subquery())) or 0
        column = getattr(JobApplication, sort_by)
        order_clause = asc(column) if sort_order == "asc" else desc(column)
        items = list(
            self.db.scalars(
                query.order_by(order_clause).offset((page - 1) * size).limit(size)
            ).all()
        )
        pages = ceil(total / size) if total else 0
        return items, total, pages

    def update(self, application: JobApplication, payload: JobApplicationUpdate) -> JobApplication:
        data = payload.model_dump(exclude_unset=True)
        if data.get("job_link") is not None:
            data["job_link"] = str(data["job_link"])
        for field, value in data.items():
            setattr(application, field, value)
        self.db.commit()
        self.db.refresh(application)
        return application

    def delete(self, application: JobApplication) -> None:
        self.db.delete(application)
        self.db.commit()

    def status_count(self, user_id: int, status: ApplicationStatus | None = None) -> int:
        query = select(func.count(JobApplication.id)).where(JobApplication.user_id == user_id)
        if status:
            query = query.where(JobApplication.status == status)
        return self.db.scalar(query) or 0

    def monthly_counts(self, user_id: int) -> list[tuple[str, int]]:
        dialect = self.db.bind.dialect.name if self.db.bind is not None else "mysql"
        if dialect == "sqlite":
            month_expr = func.strftime("%Y-%m", JobApplication.applied_date)
        else:
            month_expr = func.date_format(JobApplication.applied_date, "%Y-%m")
        rows = self.db.execute(
            select(month_expr.label("month"), func.count(JobApplication.id))
            .where(JobApplication.user_id == user_id)
            .group_by("month")
            .order_by("month")
        ).all()
        return [(row[0], row[1]) for row in rows]

    @staticmethod
    def _apply_filters(
        query: Select[tuple[JobApplication]],
        *,
        search: str | None,
        status: ApplicationStatus | None,
    ) -> Select[tuple[JobApplication]]:
        if status:
            query = query.where(JobApplication.status == status)
        if search:
            pattern = f"%{search.strip()}%"
            query = query.where(
                or_(
                    JobApplication.company_name.ilike(pattern),
                    JobApplication.role.ilike(pattern),
                    JobApplication.location.ilike(pattern),
                )
            )
        return query
