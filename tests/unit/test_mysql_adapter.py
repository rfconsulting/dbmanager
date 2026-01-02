"""Tests para MySQL Adapter."""

import pytest

from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.core.domain import ColumnType


class TestMySQLColumnTypeMapping:
    """Tests para mapeo de tipos MySQL a tipos neutros."""

    def test_integer_types(self):
        """Mapea tipos enteros."""
        assert MySQLInspector._map_column_type("INT") == ColumnType.INTEGER
        assert MySQLInspector._map_column_type("INT(11)") == ColumnType.INTEGER
        assert MySQLInspector._map_column_type("integer") == ColumnType.INTEGER

    def test_bigint_type(self):
        """Mapea BIGINT."""
        assert MySQLInspector._map_column_type("BIGINT") == ColumnType.BIGINT
        assert MySQLInspector._map_column_type("bigint(20)") == ColumnType.BIGINT

    def test_decimal_types(self):
        """Mapea tipos decimales."""
        assert MySQLInspector._map_column_type("DECIMAL(10,2)") == ColumnType.DECIMAL
        assert MySQLInspector._map_column_type("NUMERIC(8,4)") == ColumnType.DECIMAL

    def test_string_types(self):
        """Mapea tipos texto."""
        assert MySQLInspector._map_column_type("VARCHAR(255)") == ColumnType.VARCHAR
        assert MySQLInspector._map_column_type("CHAR(50)") == ColumnType.CHAR
        assert MySQLInspector._map_column_type("TEXT") == ColumnType.TEXT
        assert MySQLInspector._map_column_type("LONGTEXT") == ColumnType.LONGTEXT

    def test_datetime_types(self):
        """Mapea tipos temporales."""
        assert MySQLInspector._map_column_type("DATE") == ColumnType.DATE
        assert MySQLInspector._map_column_type("DATETIME") == ColumnType.DATETIME
        assert MySQLInspector._map_column_type("TIMESTAMP") == ColumnType.TIMESTAMP
        assert MySQLInspector._map_column_type("TIME") == ColumnType.TIME

    def test_json_type(self):
        """Mapea JSON."""
        assert MySQLInspector._map_column_type("JSON") == ColumnType.JSON

    def test_boolean_type(self):
        """Mapea BOOLEAN (TINYINT(1))."""
        assert MySQLInspector._map_column_type("TINYINT(1)") == ColumnType.BOOLEAN

    def test_unknown_type(self):
        """Mapea tipos desconocidos a UNKNOWN."""
        assert MySQLInspector._map_column_type("WEIRD_TYPE") == ColumnType.UNKNOWN
        assert MySQLInspector._map_column_type("") == ColumnType.UNKNOWN


class TestMySQLInspectorConstruction:
    """Tests para construcción del inspector."""

    def test_inspector_initialization(self):
        """Inicializa inspector con parámetros."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="testdb",
            port=3306,
        )

        assert inspector.host == "localhost"
        assert inspector.user == "root"
        assert inspector.password == "secret"
        assert inspector.database == "testdb"
        assert inspector.port == 3306

    def test_inspector_default_port(self):
        """Puerto default es 3306."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="testdb",
        )

        assert inspector.port == 3306

    def test_inspector_default_charset(self):
        """Charset default es utf8mb4."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="testdb",
        )

        assert inspector.charset == "utf8mb4"


# Tests de integración requieren BD real
# Se ejecutan solo si TEST_DB_CONNECTION_STRING está configurada

@pytest.mark.integration
class TestMySQLInspectorIntegration:
    """Tests que requieren conexión a MySQL real."""

    @pytest.fixture
    def inspector(self):
        """Inspector para BD de prueba."""
        # Usar variables de entorno en CI/CD
        import os

        host = os.getenv("TEST_DB_HOST", "localhost")
        user = os.getenv("TEST_DB_USER", "root")
        password = os.getenv("TEST_DB_PASSWORD", "")
        database = os.getenv("TEST_DB_NAME", "test_dbmanager")

        inspector = MySQLInspector(
            host=host,
            user=user,
            password=password,
            database=database,
        )

        return inspector

    def test_connection(self, inspector):
        """Verifica conexión a MySQL."""
        assert inspector.test_connection()

    def test_motor_name(self, inspector):
        """Obtiene nombre del motor."""
        inspector.connect()
        name = inspector.get_motor_name()
        inspector.disconnect()

        assert name in ["MySQL", "MariaDB"]

    def test_motor_version(self, inspector):
        """Obtiene versión del motor."""
        inspector.connect()
        version = inspector.get_motor_version()
        inspector.disconnect()

        assert version is not None
        assert len(version) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
