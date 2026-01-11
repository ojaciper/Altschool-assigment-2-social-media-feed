import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, UniqueConstraint
import uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import timezone, datetime


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    bio = Column(Text)
    avatar_url = Column(String(500))
    role = Column(String(20), default="user")
    created_at = Column(DateTime(timezone=True), default=datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=datetime.now(timezone.utc))

    # Relationships
    # posts = relationship("Post")
    # likes = relationship("Like")
    # comments = relationship("Comment")

    # following = relationship("Follow")

    # followers = relationship("Follow")
