"""DatabaseConnection model for managing database connections."""

from sqlalchemy import Column, String, Integer, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from enum import Enum
from .base import BaseModel


class DatabaseType(str, Enum):
    """Supported database types."""
    MYSQL = "mysql"
    MARIADB = "mariadb"
    POSTGRESQL = "postgresql"
    SQLITE = "sqlite"


class DatabaseConnection(BaseModel):
    """Model for storing database connection configurations."""
    
    __tablename__ = "database_connections"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    
    # Connection details
    db_type = Column(SQLEnum(DatabaseType), nullable=False, default=DatabaseType.MYSQL)
    host = Column(String(255), nullable=False)
    port = Column(Integer, nullable=False)
    username = Column(String(255), nullable=False)
    password = Column(String(255), nullable=False)  # Should be encrypted in production
    database = Column(String(255), nullable=False)
    
    # Optional settings
    ssl_enabled = Column(Integer, default=0, nullable=False)
    charset = Column(String(32), default="utf8mb4", nullable=False)
    
    # Relationships
    user = relationship("User", back_populates="database_connections")
    saved_queries = relationship(
        "SavedQuery",
        back_populates="database_connection",
        cascade="all, delete-orphan"
    )
    analyses = relationship(
        "Analysis",
        back_populates="database_connection",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self) -> str:
        return f"<DatabaseConnection(id={self.id}, name={self.name}, db_type={self.db_type})>"
    
    @property
    def connection_string(self) -> str:
        """Generate connection string for the database."""
        if self.db_type == DatabaseType.MYSQL:
            return f"mysql+pymysql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}?charset={self.charset}"
        elif self.db_type == DatabaseType.MARIADB:
            return f"mariadb+pymysql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}?charset={self.charset}"
        elif self.db_type == DatabaseType.POSTGRESQL:
            return f"postgresql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"
        elif self.db_type == DatabaseType.SQLITE:
            return f"sqlite:///{self.database}"
        else:
            raise ValueError(f"Unsupported database type: {self.db_type}")
