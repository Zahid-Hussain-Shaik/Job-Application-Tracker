from sqlalchemy.orm import Session

from app.models.job_application import ApplicationStatus
from app.repositories.application_repository import ApplicationRepository
from app.schemas.analytics import AnalyticsSummary, MonthlyStat


class AnalyticsService:
    def __init__(self, db: Session):
        self.applications = ApplicationRepository(db)

    def summary(self, user_id: int) -> AnalyticsSummary:
        return AnalyticsSummary(
            total_applications=self.applications.status_count(user_id),
            interview_count=self.applications.status_count(user_id, ApplicationStatus.interview),
            rejected_count=self.applications.status_count(user_id, ApplicationStatus.rejected),
            offers_count=self.applications.status_count(user_id, ApplicationStatus.offer),
            monthly_statistics=[
                MonthlyStat(month=month, total=total)
                for month, total in self.applications.monthly_counts(user_id)
            ],
        )

