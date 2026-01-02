"""
Tests para core/domain/entities.py

Validar:
- Creación correcta de entidades
- Serialización JSON
- Búsquedas (get_table, get_schema, etc.)
- Propiedades calculadas
"""

import pytest
import json
from dbmanager.core.domain import (
    Database,
    Schema,
    Table,
    Column,
    ColumnType,
    PrimaryKey,
    ForeignKey,
    Index,
    Constraint,
)


class TestColumn:
    """Tests para la entidad Column."""

    def test_column_creation(self):
        """Crear una columna básica."""
        col = Column(
            name="id",
            column_type=ColumnType.BIGINT,
            nullable=False,
            is_autoincrement=True,
        )
        assert col.name == "id"
        assert col.column_type == ColumnType.BIGINT
        assert col.nullable is False
        assert col.is_autoincrement is True

    def test_column_with_max_length(self):
        """Columna VARCHAR con max_length."""
        col = Column(
            name="email",
            column_type=ColumnType.VARCHAR,
            max_length=255,
            nullable=False,
        )
        assert col.name == "email"
        assert col.max_length == 255

    def test_column_with_default(self):
        """Columna con valor default."""
        col = Column(
            name="created_at",
            column_type=ColumnType.DATETIME,
            default_value="CURRENT_TIMESTAMP",
        )
        assert col.default_value == "CURRENT_TIMESTAMP"

    def test_column_decimal_precision(self):
        """Columna DECIMAL con precision y scale."""
        col = Column(
            name="price",
            column_type=ColumnType.DECIMAL,
            precision=10,
            scale=2,
        )
        assert col.precision == 10
        assert col.scale == 2

    def test_column_equality(self):
        """Dos columnas con mismo nombre son iguales."""
        col1 = Column(name="id", column_type=ColumnType.BIGINT)
        col2 = Column(name="id", column_type=ColumnType.INTEGER)
        assert col1 == col2  # Igualdad por nombre

    def test_column_hash(self):
        """Columnas pueden usarse en sets."""
        col1 = Column(name="id", column_type=ColumnType.BIGINT)
        col2 = Column(name="name", column_type=ColumnType.VARCHAR)
        col_set = {col1, col2}
        assert len(col_set) == 2


class TestPrimaryKey:
    """Tests para PrimaryKey."""

    def test_single_column_pk(self):
        """Clave primaria de una columna."""
        pk = PrimaryKey(name="PRIMARY", columns=["id"])
        assert pk.name == "PRIMARY"
        assert len(pk.columns) == 1
        assert "id" in pk.columns

    def test_composite_pk(self):
        """Clave primaria compuesta."""
        pk = PrimaryKey(
            name="PRIMARY",
            columns=["user_id", "product_id"]
        )
        assert len(pk.columns) == 2
        assert "user_id" in pk.columns
        assert "product_id" in pk.columns


class TestForeignKey:
    """Tests para ForeignKey."""

    def test_simple_fk(self):
        """Clave foránea simple."""
        fk = ForeignKey(
            name="fk_user_id",
            local_columns=["user_id"],
            referenced_table="users",
            referenced_columns=["id"],
        )
        assert fk.name == "fk_user_id"
        assert fk.local_columns == ["user_id"]
        assert fk.referenced_table == "users"

    def test_fk_with_actions(self):
        """FK con acciones CASCADE."""
        fk = ForeignKey(
            name="fk_order_user",
            local_columns=["user_id"],
            referenced_table="users",
            referenced_columns=["id"],
            on_delete="CASCADE",
            on_update="CASCADE",
        )
        assert fk.on_delete == "CASCADE"
        assert fk.on_update == "CASCADE"

    def test_composite_fk(self):
        """FK compuesta (múltiples columnas)."""
        fk = ForeignKey(
            name="fk_composite",
            local_columns=["order_id", "line_item"],
            referenced_table="order_items",
            referenced_columns=["order_id", "line_num"],
        )
        assert len(fk.local_columns) == 2
        assert len(fk.referenced_columns) == 2


class TestTable:
    """Tests para Table."""

    @pytest.fixture
    def sample_table(self):
        """Tabla de prueba."""
        table = Table(
            name="users",
            schema="public",
        )
        # Agregar columnas
        table.columns = [
            Column(name="id", column_type=ColumnType.BIGINT, nullable=False),
            Column(name="email", column_type=ColumnType.VARCHAR, max_length=255),
            Column(name="created_at", column_type=ColumnType.DATETIME),
        ]
        # PK
        table.primary_key = PrimaryKey(name="PRIMARY", columns=["id"])
        return table

    def test_table_creation(self):
        """Crear tabla básica."""
        table = Table(name="users", schema="public")
        assert table.name == "users"
        assert table.schema == "public"
        assert len(table.columns) == 0

    def test_get_column(self, sample_table):
        """Buscar columna por nombre."""
        col = sample_table.get_column("id")
        assert col is not None
        assert col.name == "id"

    def test_get_column_not_found(self, sample_table):
        """Columna no existe."""
        col = sample_table.get_column("nonexistent")
        assert col is None

    def test_fully_qualified_name(self, sample_table):
        """Nombre completamente cualificado."""
        fqn = sample_table.fully_qualified_name
        assert fqn == "public.users"

    def test_table_equality(self):
        """Tablas con mismo nombre y schema son iguales."""
        t1 = Table(name="users", schema="public")
        t2 = Table(name="users", schema="public")
        assert t1 == t2

    def test_table_hash(self):
        """Tablas pueden usarse en sets."""
        t1 = Table(name="users", schema="public")
        t2 = Table(name="posts", schema="public")
        table_set = {t1, t2}
        assert len(table_set) == 2


class TestSchema:
    """Tests para Schema."""

    def test_schema_creation(self):
        """Crear esquema."""
        schema = Schema(name="public")
        assert schema.name == "public"
        assert len(schema.tables) == 0

    def test_get_table(self):
        """Buscar tabla en esquema."""
        schema = Schema(name="public")
        table = Table(name="users", schema="public")
        schema.tables.append(table)

        found = schema.get_table("users")
        assert found is not None
        assert found.name == "users"

    def test_get_table_not_found(self):
        """Tabla no existe."""
        schema = Schema(name="public")
        found = schema.get_table("nonexistent")
        assert found is None


class TestDatabase:
    """Tests para Database."""

    @pytest.fixture
    def sample_db(self):
        """Base de datos de prueba."""
        db = Database(name="myapp", motor="MySQL")
        schema = Schema(name="myapp")

        # Agregar tabla
        table = Table(name="users", schema="myapp")
        table.columns = [
            Column(name="id", column_type=ColumnType.BIGINT, nullable=False),
        ]
        table.primary_key = PrimaryKey(name="PRIMARY", columns=["id"])

        schema.tables.append(table)
        db.schemas.append(schema)
        return db

    def test_database_creation(self):
        """Crear base de datos."""
        db = Database(name="myapp", motor="MySQL")
        assert db.name == "myapp"
        assert db.motor == "MySQL"

    def test_get_schema(self, sample_db):
        """Buscar esquema."""
        schema = sample_db.get_schema("myapp")
        assert schema is not None
        assert schema.name == "myapp"

    def test_table_count(self, sample_db):
        """Contar tablas."""
        assert sample_db.table_count == 1

    def test_all_tables(self, sample_db):
        """Obtener todas las tablas."""
        tables = sample_db.all_tables()
        assert len(tables) == 1
        assert tables[0].name == "users"

    def test_database_serialization(self, sample_db):
        """Serializar a JSON."""
        import dataclasses
        data = dataclasses.asdict(sample_db)
        json_str = json.dumps(data, default=str)
        assert json_str is not None
        assert "myapp" in json_str


class TestIndex:
    """Tests para Index."""

    def test_simple_index(self):
        """Índice simple."""
        idx = Index(name="idx_email", columns=["email"])
        assert idx.name == "idx_email"
        assert "email" in idx.columns

    def test_unique_index(self):
        """Índice único."""
        idx = Index(name="uq_email", columns=["email"], is_unique=True)
        assert idx.is_unique is True

    def test_composite_index(self):
        """Índice compuesto."""
        idx = Index(
            name="idx_user_created",
            columns=["user_id", "created_at"]
        )
        assert len(idx.columns) == 2


class TestConstraint:
    """Tests para Constraint."""

    def test_unique_constraint(self):
        """Constraint UNIQUE."""
        c = Constraint(
            name="uq_email",
            type="UNIQUE",
            columns=["email"]
        )
        assert c.type == "UNIQUE"
        assert "email" in c.columns

    def test_check_constraint(self):
        """Constraint CHECK."""
        c = Constraint(
            name="chk_age",
            type="CHECK",
            definition="age >= 18"
        )
        assert c.definition == "age >= 18"
