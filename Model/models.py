from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from Database.database import Base

class Risk(Base):
    __tablename__ = "risks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    priority = Column(Integer, nullable=False)
    status = Column(String, default="open")
    category = Column(String, nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    due_date = Column(String, nullable=True)

    # Relationships
    creator = relationship("User", foreign_keys=[created_by], back_populates="risks_created")
    assignee = relationship("User", foreign_keys=[assigned_to], back_populates="risks_assigned")

class User(Base):
    __tablename__ = "user"

    user_id = Column(Integer, primary_key=True)
    user_name = Column(String)
    user_role = Column(String)
    user_email = Column(String)
    user_password = Column(String)
