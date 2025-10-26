from sqlalchemy import Column, Integer, DateTime, Boolean, String

from app.db.db_config import Base


class Task(Base):
    __tablename__ = "task"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    is_done = Column(Boolean, default=False)
    deadline = Column(DateTime, nullable=False)

