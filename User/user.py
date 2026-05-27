from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from Database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String(120), nullable=False)

    # Relationships back to Risk
    risks_created = relationship("Risk", foreign_keys="Risk.created_by", back_populates="creator")
    risks_assigned = relationship("Risk", foreign_keys="Risk.assigned_to", back_populates="assignee")
