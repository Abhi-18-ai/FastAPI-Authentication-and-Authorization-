import uuid
from datetime import datetime
from sqlalchemy import (
    String,
    Boolean,
    DateTime,
    Uuid,
    func,
    UniqueConstraint,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column
from src.database.base import Base

class User(Base):

    __tablename__ = "users"

    # Primary Key
    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    # Username
    username: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    # Email
    email: Mapped[str] = mapped_column(
        String(254),
        nullable=False
    )

    # Hashed Password
    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Account Status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default="true",
        nullable=False
    )

    # Email Verification Status
    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="false",
        nullable=False
    )

    # Timestamps
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Database Constraints
    __table_args__ = (
        UniqueConstraint(
            "username",
            name="uq_users_username"
        ),
        UniqueConstraint(
            "email",
            name="uq_users_email"
        ),
        CheckConstraint(
            "char_length(username) >= 3",
            name="ck_users_username_min_length"
        ),
    )

    def __repr__(self):
        return f"<User id={self.id} email={self.email}>"