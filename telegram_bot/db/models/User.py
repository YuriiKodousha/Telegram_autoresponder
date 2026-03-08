from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, String
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from typing import List
from datetime import datetime

from db.models.Base import Base


class User(Base):
	__tablename__ = "users"

	id: Mapped[int] = mapped_column(primary_key=True)
	telegram_id: Mapped[int] = mapped_column(unique=True, nullable=False)
	username: Mapped[str | None] = mapped_column()
	language: Mapped[str] = mapped_column(default="en")
	created_at: Mapped[datetime] = mapped_column(server_default=func.now())

	chat_as_user1: Mapped[List["Chat"]] = relationship(back_populates="user1", foreign_keys="Chat.user1_id")
	chat_as_user2: Mapped[List["Chat"]] = relationship(back_populates="user2", foreign_keys="Chat.user2_id")

