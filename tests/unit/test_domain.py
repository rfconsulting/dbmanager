"""Tests del Core Domain - Entidades agnósticas."""

import pytest
from datetime import datetime

from dbmanager.core.domain import (
    Database,
    Schema,
    Table,
    Column,
    ColumnType,
    PrimaryKey,
    ForeignKey,
    Index,
    Relation,
)


class TestColumnType:
    """Tests para ColumnType enum."""

    def test_column_type_values(self):
        """Verifica que enum tiene tipos esperados."""
        assert ColumnType.INTEGER.value == "INTEGER"
        assert ColumnType.VARCHAR.value == "VARCHAR"
        assert ColumnType.DATETIME.value == "DATETIME"
        assert ColumnType.UNKNOWN.value == "UNKNOWN"

    def test_column_type_comparison(self):
        """Verifica comparación entre tipos."""
        assert ColumnType.INTEGER != ColumnType.VARCHAR
        assert ColumnType.INTEGER == ColumnType.INTEGER


class TestColumn:
    """Tests para entidad Column."""

    def test_column_creation(self):
        """Crea columna básica."""
        col = Column(
            name="user_id",
            column_type=ColumnType.INTEGER,
            nullable=False,
            is_autoincrement=True,
        )

        assert col.name == "user_id"
        assert col.column_type == ColumnType.INTEGER
        assert not col.nullable
        assert col.is_autoincrement

    def test_column_with_defaults(self):
        """Columna con valores por defecto."""
        col = Column(
            name="created_at",
            column_type=ColumnType.DATETIME,
            default_value="CURRENT_TIMESTAMP",
        )

        assert col.default_value == "CURRENT_TIMESTAMP"
        assert col.nullable is True  # Default


class TestTable:
    """Tests para entidad Table."""

    def test_table_creation(self):
        """Crea tabla básica."""
        table = Table(
            name="users",
            schema="mydb",
        )

        assert table.name == "users"
        assert table.schema == "mydb"
        assert table.columns == []
        assert table.fully_qualified_name == "mydb.users"

    def test_table_with_columns(self):
        """Tabla con columnas."""
        col1 = Column(name="id", column_type=ColumnType.INTEGER)
        col2 = Column(name="email", column_type=ColumnType.VARCHAR)

        table = Table(
            name="users",
            schema="mydb",
            columns=[col1, col2],
        )

        assert len(table.columns) == 2
        assert table.get_column("id") == col1
        assert table.get_column("email") == col2
        assert table.get_column("nonexistent") is None

    def test_table_with_primary_key(self):
        """Tabla con clave primaria."""
        pk = PrimaryKey(name="PRIMARY", columns=["id"])
        table = Table(
            name="users",
            schema="mydb",
            primary_key=pk,
        )

        assert table.primary_key.name == "PRIMARY"
        assert "id" in table.primary_key.columns

    def test_table_with_foreign_keys(self):
        """Tabla con claves foráneas."""
        fk = ForeignKey(
            name="fk_users_roles",
            local_columns=["role_id"],
            referenced_table="roles",
            referenced_columns=["id"],
        )

        table = Table(
            name="users",
            schema="mydb",
            foreign_keys=[fk],
        )

        assert len(table.foreign_keys) == 1
        assert table.foreign_keys[0].name == "fk_users_roles"

    def test_table_with_indexes(self):
        """Tabla con índices."""
        idx = Index(
            name="idx_email",
            columns=["email"],
            is_unique=True,
        )

        table = Table(
            name="users",
            schema="mydb",
            indexes=[idx],
        )

        assert len(table.indexes) == 1
        assert table.indexes[0].is_unique


class TestSchema:
    """Tests para entidad Schema."""

    def test_schema_creation(self):
        """Crea esquema básico."""
        schema = Schema(name="mydb")

        assert schema.name == "mydb"
        assert schema.tables == []

    def test_schema_with_tables(self):
        """Esquema con tablas."""
        table1 = Table(name="users", schema="mydb")
        table2 = Table(name="posts", schema="mydb")

        schema = Schema(
            name="mydb",
            tables=[table1, table2],
        )

        assert len(schema.tables) == 2
        assert schema.get_table("users") == table1
        assert schema.get_table("nonexistent") is None


class TestDatabase:
    """Tests para entidad Database."""

    def test_database_creation(self):
        """Crea base de datos básica."""
        db = Database(
            name="mydb",
            motor="MySQL",
            version="8.0.33",
        )

        assert db.name == "mydb"
        assert db.motor == "MySQL"
        assert db.version == "8.0.33"
        assert db.table_count == 0

    def test_database_with_schemas(self):
        """Base con esquemas."""
        table1 = Table(name="users", schema="mydb")
        table2 = Table(name="posts", schema="mydb")
        schema = Schema(name="mydb", tables=[table1, table2])

        db = Database(name="mydb", schemas=[schema], motor="MySQL")

        assert len(db.schemas) == 1
        assert db.table_count == 2
        assert len(db.all_tables()) == 2

    def test_database_statistics(self):
        """Estadísticas de base de datos."""
        table = Table(name="users", schema="mydb")
        schema = Schema(name="mydb", tables=[table])
        db = Database(name="mydb", schemas=[schema])

        assert db.table_count == 1
        assert db.view_count == 0
        assert db.procedure_count == 0
        assert db.function_count == 0


class TestRelation:
    """Tests para entidad Relation."""

    def test_relation_creation(self):
        """Crea relación entre tablas."""
        fk = ForeignKey(
            name="fk_posts_users",
            local_columns=["user_id"],
            referenced_table="users",
            referenced_columns=["id"],
        )

        relation = Relation(
            name="posts_users",
            source_table="posts",
            source_schema="mydb",
            target_table="users",
            target_schema="mydb",
            foreign_key=fk,
        )

        assert relation.source_fully_qualified == "mydb.posts"
        assert relation.target_fully_qualified == "mydb.users"
        assert relation.cardinality == "1:N"


class TestIntegration:
    """Tests de integración entre entidades."""

    def test_complete_database_model(self):
        """Construye modelo completo de BD."""
        # Crear tablas
        users_table = Table(
            name="users",
            schema="mydb",
            columns=[
                Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
                Column(name="email", column_type=ColumnType.VARCHAR),
            ],
            primary_key=PrimaryKey(name="PRIMARY", columns=["id"]),
        )

        posts_table = Table(
            name="posts",
            schema="mydb",
            columns=[
                Column(name="id", column_type=ColumnType.INTEGER),
                Column(name="user_id", column_type=ColumnType.INTEGER),
                Column(name="title", column_type=ColumnType.VARCHAR),
            ],
            foreign_keys=[
                ForeignKey(
                    name="fk_posts_users",
                    local_columns=["user_id"],
                    referenced_table="users",
                    referenced_columns=["id"],
                )
            ],
        )

        # Crear esquema
        schema = Schema(
            name="mydb",
            tables=[users_table, posts_table],
            charset="utf8mb4",
        )

        # Crear base de datos
        db = Database(
            name="mydb",
            schemas=[schema],
            motor="MySQL",
            version="8.0.33",
        )

        # Verificaciones
        assert db.table_count == 2
        assert db.get_schema("mydb") is not None
        assert db.get_schema("mydb").get_table("users") is not None
        assert len(posts_table.foreign_keys) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
