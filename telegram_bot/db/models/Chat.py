from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from typing import List
from datetime import datetime

from db.models.Base import Base

class Chat(Base):
	__tablename__ = "chats"

	id: Mapped[int] = mapped_column(primary_key=True)
	user1_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
	user2_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
	created_at: Mapped[datetime] = mapped_column(server_default=func.now())

	user1: Mapped["User"] = relationship(back_populates="chat_as_user1", foreign_keys=[user1_id])
	user2: Mapped["User"] = relationship(back_populates="chat_as_user2", foreign_keys=[user2_id])

	messages: Mapped[List["Message"]] = relationship(back_populates="chat", cascade="all, delete-orphan")