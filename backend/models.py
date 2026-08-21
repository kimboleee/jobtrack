from sqlalchemy import Column, Integer, String, Text, Date, DateTime
from sqlalchemy.sql import func

from database import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    company = Column(String, nullable=False)
    position = Column(String, nullable=False)

    status = Column(String, nullable=False, default="Submitted")

    location = Column(String, nullable=True)
    work_type = Column(String, nullable=True)

    job_url = Column(String, nullable=True)
    portal_url = Column(String, nullable=True)

    notes = Column(Text, nullable=True)

    date_applied = Column(Date, nullable=True)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )