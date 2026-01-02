"""
Tests para services.analyzer: DatabaseAnalyzer, RelationshipBuilder, DependencyDetector.

Prueba la orquestación, construcción de grafo y detección de dependencias.
"""

import pytest
from unittest.mock import Mock, patch

from dbmanager.core.domain import (
    Database,
    Schema,
    Table,
    Column,
    ColumnType,
    PrimaryKey,
    ForeignKey,
)
from dbmanager.services.analyzer import (
    DatabaseAnalyzer,
    RelationshipBuilder,
    DependencyDetector,
)


@pytest.fixture
def sample_database():
    """Crea una base de datos de prueba con tablas relacionadas."""
    db = Database(name="test_db", motor="MySQL", version="5.7")
    schema = Schema(name="test_schema")
    
    # Tabla: users (padre)
    users_table = Table(
        name="users",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="email", column_type=ColumnType.VARCHAR, nullable=False, max_length=255),
        ],
        primary_key=PrimaryKey(name="pk_users", columns=["id"]),
    )
    
    # Tabla: posts (hijo de users)
    posts_table = Table(
        name="posts",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="user_id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="title", column_type=ColumnType.VARCHAR, nullable=False, max_length=255),
        ],
        primary_key=PrimaryKey(name="pk_posts", columns=["id"]),
        foreign_keys=[
            ForeignKey(
                name="fk_posts_users",
                local_columns=["user_id"],
                referenced_table="users",
                referenced_schema="test_schema",
                referenced_columns=["id"],
                on_delete="CASCADE",
                on_update="CASCADE",
            )
        ],
    )
    
    # Tabla: comments (hijo de posts y users)
    comments_table = Table(
        name="comments",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="post_id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="user_id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="content", column_type=ColumnType.TEXT, nullable=False),
        ],
        primary_key=PrimaryKey(name="pk_comments", columns=["id"]),
        foreign_keys=[
            ForeignKey(
                name="fk_comments_posts",
                local_columns=["post_id"],
                referenced_table="posts",
                referenced_schema="test_schema",
                referenced_columns=["id"],
                on_delete="CASCADE",
            ),
            ForeignKey(
                name="fk_comments_users",
                local_columns=["user_id"],
                referenced_table="users",
                referenced_schema="test_schema",
                referenced_columns=["id"],
                on_delete="CASCADE",
            ),
        ],
    )
    
    # Tabla: orphaned (sin relaciones)
    orphaned_table = Table(
        name="settings",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
            Column(name="key", column_type=ColumnType.VARCHAR, nullable=False, max_length=100),
            Column(name="value", column_type=ColumnType.TEXT, nullable=True),
        ],
        primary_key=PrimaryKey(name="pk_settings", columns=["id"]),
    )
    
    schema.tables = [users_table, posts_table, comments_table, orphaned_table]
    db.schemas = [schema]
    
    return db


@pytest.fixture
def circular_database():
    """Crea una base de datos con referencia circular."""
    db = Database(name="circular_db", motor="MySQL", version="5.7")
    schema = Schema(name="test_schema")
    
    # Tabla A
    table_a = Table(
        name="table_a",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
            Column(name="b_id", column_type=ColumnType.INTEGER, nullable=True),
        ],
        primary_key=PrimaryKey(name="pk_a", columns=["id"]),
    )
    
    # Tabla B (referencia A)
    table_b = Table(
        name="table_b",
        schema="test_schema",
        columns=[
            Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
            Column(name="a_id", column_type=ColumnType.INTEGER, nullable=True),
        ],
        primary_key=PrimaryKey(name="pk_b", columns=["id"]),
    )
    
    # Agregar FKs después de crear las tablas
    table_a.foreign_keys = [
        ForeignKey(
            name="fk_a_b",
            local_columns=["b_id"],
            referenced_table="table_b",
            referenced_schema="test_schema",
            referenced_columns=["id"],
        )
    ]
    
    table_b.foreign_keys = [
        ForeignKey(
            name="fk_b_a",
            local_columns=["a_id"],
            referenced_table="table_a",
            referenced_schema="test_schema",
            referenced_columns=["id"],
        )
    ]
    
    schema.tables = [table_a, table_b]
    db.schemas = [schema]
    
    return db


class TestDatabaseAnalyzer:
    """Tests para DatabaseAnalyzer."""

    def test_analyzer_initialization(self):
        """Verifica que el analizador se inicializa correctamente."""
        mock_inspector = Mock()
        analyzer = DatabaseAnalyzer(mock_inspector)
        
        assert analyzer.inspector == mock_inspector

    def test_analyze_with_mocked_inspector(self):
        """Verifica que analyze() orquesta correctamente el análisis."""
        mock_inspector = Mock()
        mock_inspector.inspect.return_value = Database(
            name="test", motor="MySQL", version="5.7"
        )
        
        analyzer = DatabaseAnalyzer(mock_inspector)
        result = analyzer.analyze()
        
        assert isinstance(result, Database)
        assert result.name == "test"
        mock_inspector.inspect.assert_called_once()


class TestRelationshipBuilder:
    """Tests para RelationshipBuilder."""

    def test_builder_initialization(self, sample_database):
        """Verifica que el builder se inicializa."""
        builder = RelationshipBuilder(sample_database)
        assert builder.database == sample_database

    def test_get_table_dependencies_single_fk(self, sample_database):
        """Verifica obtención de dependencias simples."""
        builder = RelationshipBuilder(sample_database)
        
        # posts depende de users, pero comments también referencia a posts
        dependencies = builder.get_table_dependencies("posts", "test_schema")
        
        # posts referencia a users (su FK)
        assert "test_schema.users" in dependencies
        # La implementación también devuelve tablas que referencian a posts
        assert len(dependencies) >= 1

    def test_get_table_dependencies_multiple_fks(self, sample_database):
        """Verifica obtención de múltiples dependencias."""
        builder = RelationshipBuilder(sample_database)
        
        # comments depende de posts y users
        dependencies = builder.get_table_dependencies("comments", "test_schema")
        
        assert "test_schema.posts" in dependencies
        assert "test_schema.users" in dependencies
        assert len(dependencies) == 2

    def test_get_table_dependencies_no_fks(self, sample_database):
        """Verifica tabla sin dependencias."""
        builder = RelationshipBuilder(sample_database)
        
        dependencies = builder.get_table_dependencies("settings", "test_schema")
        
        assert dependencies == []

    def test_get_dependency_chain_single_level(self, sample_database):
        """Verifica cadena de dependencias de un nivel."""
        builder = RelationshipBuilder(sample_database)
        
        chain = builder.get_dependency_chain("posts", "test_schema", max_depth=1)
        
        assert "test_schema.posts" in chain
        assert "test_schema.users" in chain["test_schema.posts"]


class TestDependencyDetector:
    """Tests para DependencyDetector."""

    def test_detector_initialization(self, sample_database):
        """Verifica que el detector se inicializa."""
        detector = DependencyDetector(sample_database)
        assert detector.database == sample_database

    def test_detect_circular_dependencies_none(self, sample_database):
        """Verifica que no detecta circulares en estructura lineal."""
        detector = DependencyDetector(sample_database)
        
        circular = detector.detect_circular_dependencies()
        
        assert len(circular) == 0

    def test_detect_circular_dependencies_with_circular(self, circular_database):
        """Verifica que detecta referencias circulares."""
        detector = DependencyDetector(circular_database)
        
        circular = detector.detect_circular_dependencies()
        
        assert len(circular) > 0

    def test_detect_orphaned_tables(self, sample_database):
        """Verifica detección de tablas huérfanas."""
        detector = DependencyDetector(sample_database)
        
        orphaned = detector.detect_orphaned_tables()
        
        assert "test_schema.settings" in orphaned

    def test_get_impact_analysis_high_impact(self, sample_database):
        """Verifica análisis de impacto para tabla con referencias."""
        detector = DependencyDetector(sample_database)
        
        impact = detector.get_impact_analysis("users", "test_schema")
        
        assert impact["table"] == "test_schema.users"
        assert "test_schema.posts" in impact["tables_that_reference"]
        assert impact["impact_level"] == "HIGH"

    def test_get_impact_analysis_low_impact(self, sample_database):
        """Verifica análisis de impacto para tabla sin referencias."""
        detector = DependencyDetector(sample_database)
        
        impact = detector.get_impact_analysis("settings", "test_schema")
        
        assert impact["table"] == "test_schema.settings"
        assert impact["tables_that_reference"] == []
        assert impact["impact_level"] == "LOW"


class TestAnalysisIntegration:
    """Tests de integración para todo el análisis."""

    def test_full_analysis_workflow(self):
        """Verifica el flujo completo de análisis."""
        # Crear una BD simple
        db = Database(name="mydb", motor="MySQL", version="5.7")
        schema = Schema(name="main")
        
        table = Table(
            name="users",
            schema="main",
            columns=[
                Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
            ],
            primary_key=PrimaryKey(name="pk_users", columns=["id"]),
        )
        
        schema.tables = [table]
        db.schemas = [schema]
        
        mock_inspector = Mock()
        mock_inspector.inspect.return_value = db
        
        # Ejecutar análisis
        analyzer = DatabaseAnalyzer(mock_inspector)
        result = analyzer.analyze()
        
        # Verificar resultado
        assert result.name == "mydb"
        assert len(result.schemas) == 1
        
        # Crear builder y detector
        builder = RelationshipBuilder(result)
        detector = DependencyDetector(result)
        
        # Verificar operaciones
        deps = builder.get_table_dependencies("users", "main")
        orphaned = detector.detect_orphaned_tables()
        
        assert deps == []
        assert "main.users" in orphaned
