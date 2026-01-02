"""Tests for SQLAlchemy models."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.app.models import Base, User, DatabaseConnection, SavedQuery, Analysis
from backend.app.models.connection import DatabaseType


@pytest.fixture
def db_engine():
    """Create in-memory SQLite database for testing."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session(db_engine):
    """Create database session for testing."""
    SessionLocal = sessionmaker(bind=db_engine)
    session = SessionLocal()
    yield session
    session.close()


class TestUserModel:
    """Tests for User model."""
    
    def test_create_user(self, db_session):
        """Test creating a user."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
            full_name="Test User",
            is_active=True,
        )
        db_session.add(user)
        db_session.commit()
        
        assert user.id is not None
        assert user.email == "test@example.com"
        assert user.is_active is True
        assert user.is_superuser is False
    
    def test_user_repr(self, db_session):
        """Test user repr."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        assert "testuser" in repr(user)
        assert "test@example.com" in repr(user)
    
    def test_user_relationships(self, db_session):
        """Test user relationships."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        assert user.database_connections == []
        assert user.saved_queries == []
        assert user.analyses == []


class TestDatabaseConnectionModel:
    """Tests for DatabaseConnection model."""
    
    def test_create_mysql_connection(self, db_session):
        """Test creating a MySQL database connection."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        db_session.add(conn)
        db_session.commit()
        
        assert conn.id is not None
        assert conn.db_type == DatabaseType.MYSQL
        assert conn.charset == "utf8mb4"
    
    def test_connection_string_mysql(self, db_session):
        """Test MySQL connection string generation."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        
        expected = "mysql+pymysql://root:password@localhost:3306/testdb?charset=utf8mb4"
        assert conn.connection_string == expected
    
    def test_connection_string_postgresql(self, db_session):
        """Test PostgreSQL connection string generation."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local PostgreSQL",
            db_type=DatabaseType.POSTGRESQL,
            host="localhost",
            port=5432,
            username="postgres",
            password="password",
            database="testdb",
        )
        
        expected = "postgresql://postgres:password@localhost:5432/testdb"
        assert conn.connection_string == expected
    
    def test_connection_repr(self, db_session):
        """Test connection repr."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        db_session.add(conn)
        db_session.commit()
        
        assert "Local MySQL" in repr(conn)
        assert "mysql" in repr(conn)


class TestSavedQueryModel:
    """Tests for SavedQuery model."""
    
    def test_create_saved_query(self, db_session):
        """Test creating a saved query."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        db_session.add(conn)
        db_session.commit()
        
        query = SavedQuery(
            user_id=user.id,
            database_connection_id=conn.id,
            name="Get Users",
            query_text="SELECT * FROM users",
        )
        db_session.add(query)
        db_session.commit()
        
        assert query.id is not None
        assert query.name == "Get Users"


class TestAnalysisModel:
    """Tests for Analysis model."""
    
    def test_create_analysis(self, db_session):
        """Test creating an analysis."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        db_session.add(conn)
        db_session.commit()
        
        analysis = Analysis(
            user_id=user.id,
            database_connection_id=conn.id,
            name="DB Analysis",
            status="pending",
        )
        db_session.add(analysis)
        db_session.commit()
        
        assert analysis.id is not None
        assert analysis.status == "pending"
    
    def test_analysis_repr(self, db_session):
        """Test analysis repr."""
        user = User(
            email="test@example.com",
            username="testuser",
            hashed_password="hashed_pwd123",
        )
        db_session.add(user)
        db_session.commit()
        
        conn = DatabaseConnection(
            user_id=user.id,
            name="Local MySQL",
            db_type=DatabaseType.MYSQL,
            host="localhost",
            port=3306,
            username="root",
            password="password",
            database="testdb",
        )
        db_session.add(conn)
        db_session.commit()
        
        analysis = Analysis(
            user_id=user.id,
            database_connection_id=conn.id,
            name="DB Analysis",
            status="pending",
        )
        db_session.add(analysis)
        db_session.commit()
        
        assert "DB Analysis" in repr(analysis)
        assert "pending" in repr(analysis)
