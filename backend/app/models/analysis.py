"""Analysis model for storing database analysis results."""

from sqlalchemy import Column, String, Integer, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from .base import BaseModel


class Analysis(BaseModel):
    """Model for storing database analysis results."""
    
    __tablename__ = "analyses"
    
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
    
    # Analysis metadata
    schema_count = Column(Integer, nullable=True)
    table_count = Column(Integer, nullable=True)
    column_count = Column(Integer, nullable=True)
    index_count = Column(Integer, nullable=True)
    
    # Analysis results (stored as JSON)
    schemas = Column(JSON, nullable=True)
    tables = Column(JSON, nullable=True)
    relationships = Column(JSON, nullable=True)
    statistics = Column(JSON, nullable=True)
    
    # Status
    status = Column(String(50), default="pending", nullable=False)
    error_message = Column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="analyses")
    database_connection = relationship("DatabaseConnection", back_populates="analyses")
    
    def __repr__(self) -> str:
        return f"<Analysis(id={self.id}, name={self.name}, status={self.status})>"
