from sqlalchemy import Column, Integer, String, Boolean, DateTime
from app.database import Base
import uuid
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

class User(Base):
    
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(1000), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(255))

class TaskStatus(Base):
    __tablename__ = "task_statuses"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    task_id: Mapped[str] = mapped_column(String(36))
