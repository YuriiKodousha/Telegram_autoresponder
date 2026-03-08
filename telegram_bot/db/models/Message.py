from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from typing import List
from datetime import datetime

from db.models.Base import Base
from db.models.Chat import Chat
from db.models.User import User

class Message(Base):
	__tablename__ = "message"
	
	id: Mapped[int] = mapped_column(primary_key=True)
	chat_id: Mapped[int] = mapped_column(ForeignKey("chats.id"), nullable=False)
	sender_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

	content: Mapped[dict] = mapped_column(JSON, nullable=False)
	created_at: Mapped[datetime] = mapped_column(server_default=func.now())

	chat: Mapped[Chat] = relationship(back_populates="messages")
	sender: Mapped[User] = relationship()