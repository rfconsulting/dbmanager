"""SavedQuery model for storing user's saved SQL queries."""

from sqlalchemy import Column, String, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class SavedQuery(BaseModel):
    """Model for storing user's saved SQL queries."""
    
    __tablename__ = "saved_queries"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    database_connection_id = Column(
        Integer,
        ForeignKey("database_connections.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    query_text = Column(Text, nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="saved_queries")
    database_connection = relationship("DatabaseConnection", back_populates="saved_queries")
    
    def __repr__(self) -> str:
        return f"<SavedQuery(id={self.id}, name={self.name}, user_id={self.user_id})>"
