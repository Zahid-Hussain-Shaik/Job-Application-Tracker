"""initial schema

Revision ID: 20260506_0001
Revises:
Create Date: 2026-05-06
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "20260506_0001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

status_enum = sa.Enum(
    "applied",
    "interview",
    "rejected",
    "offer",
    "accepted",
    "withdrawn",
    name="applicationstatus",
)


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("full_name", sa.String(length=120), nullable=False),
        sa.Column("hashed_password", sa.String(length=255), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )
    op.create_index(op.f("ix_users_email"), "users", ["email"], unique=False)
    op.create_index(op.f("ix_users_id"), "users", ["id"], unique=False)

    op.create_table(
        "job_applications",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("company_name", sa.String(length=160), nullable=False),
        sa.Column("role", sa.String(length=160), nullable=False),
        sa.Column("job_link", sa.String(length=600), nullable=True),
        sa.Column("location", sa.String(length=160), nullable=True),
        sa.Column("salary", sa.Numeric(precision=12, scale=2), nullable=True),
        sa.Column("status", status_enum, nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("applied_date", sa.Date(), nullable=False),
        sa.Column("follow_up_date", sa.Date(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_job_applications_id"), "job_applications", ["id"], unique=False)
    op.create_index(
        "ix_applications_user_applied_date", "job_applications", ["user_id", "applied_date"]
    )
    op.create_index("ix_applications_user_company", "job_applications", ["user_id", "company_name"])
    op.create_index(
        "ix_applications_user_follow_up_date", "job_applications", ["user_id", "follow_up_date"]
    )
    op.create_index("ix_applications_user_role", "job_applications", ["user_id", "role"])
    op.create_index("ix_applications_user_status", "job_applications", ["user_id", "status"])


def downgrade() -> None:
    op.drop_index("ix_applications_user_status", table_name="job_applications")
    op.drop_index("ix_applications_user_role", table_name="job_applications")
    op.drop_index("ix_applications_user_follow_up_date", table_name="job_applications")
    op.drop_index("ix_applications_user_company", table_name="job_applications")
    op.drop_index("ix_applications_user_applied_date", table_name="job_applications")
    op.drop_index(op.f("ix_job_applications_id"), table_name="job_applications")
    op.drop_table("job_applications")
    op.drop_index(op.f("ix_users_id"), table_name="users")
    op.drop_index(op.f("ix_users_email"), table_name="users")
    op.drop_table("users")

