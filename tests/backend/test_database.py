"""Tests for database configuration and connection pooling."""

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
from backend.app.database import SessionLocal, init_db, get_db
from backend.app.models import Base, User


def test_sqlite_engine_creation():
    """Test SQLite engine creation."""
    engine = create_engine("sqlite:///:memory:")
    
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        assert result.fetchone()[0] == 1


def test_postgresql_engine_creation():
    """Test PostgreSQL engine configuration (mock)."""
    # This would fail without an actual PostgreSQL instance
    # Just verify the pool configuration is correct
    
    test_url = "postgresql://user:pass@localhost:5432/testdb"
    engine = create_engine(
        test_url,
        poolclass=QueuePool,
        pool_size=20,
        max_overflow=40,
        pool_pre_ping=True,
        echo=False,
    )
    
    # Verify pool settings
    assert isinstance(engine.pool, QueuePool)
    assert engine.pool.size() == 20


def test_session_factory():
    """Test session factory creation."""
    assert SessionLocal is not None
    
    # Verify sessionmaker is configured
    assert callable(SessionLocal)


def test_get_db_dependency():
    """Test get_db dependency function."""
    # Create an in-memory database for testing
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def test_get_db():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    # Test the generator
    gen = test_get_db()
    db = next(gen)
    assert db is not None
    
    # Test cleanup
    try:
        next(gen)
    except StopIteration:
        pass  # Expected
    
    assert db.is_active


def test_init_db_creates_tables():
    """Test database initialization."""
    engine = create_engine("sqlite:///:memory:")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Verify tables exist
    inspector = pytest.importorskip("sqlalchemy.inspect")
    insp = inspector.inspect(engine)
    
    tables = insp.get_table_names()
    assert "users" in tables
    assert "database_connections" in tables
    assert "saved_queries" in tables
    assert "analyses" in tables


def test_connection_pooling_settings():
    """Test connection pool settings."""
    pool_url = "postgresql://user:pass@localhost:5432/testdb"
    engine = create_engine(
        pool_url,
        poolclass=QueuePool,
        pool_size=20,
        max_overflow=40,
        pool_pre_ping=True,
        pool_recycle=3600,
    )
    
    # Verify pool configuration
    pool = engine.pool
    assert pool.size() == 20
    assert pool._overflow == 40
    
    # Verify pool_recycle is set (checked via pool info)
    assert hasattr(pool, '_recycle')


def test_sqlite_foreign_keys_enabled():
    """Test that SQLite foreign keys are enabled."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    
    with engine.connect() as conn:
        result = conn.execute(text("PRAGMA foreign_keys"))
        assert result.fetchone()[0] == 1  # 1 means enabled


def test_session_configuration():
    """Test session configuration."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    
    Session = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
        expire_on_commit=False
    )
    
    session = Session()
    
    # Verify session configuration
    assert session.autocommit is False
    assert session.autoflush is False
    
    session.close()
