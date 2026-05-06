from pydantic import BaseModel


class MonthlyStat(BaseModel):
    month: str
    total: int


class AnalyticsSummary(BaseModel):
    total_applications: int
    interview_count: int
    rejected_count: int
    offers_count: int
    monthly_statistics: list[MonthlyStat]

