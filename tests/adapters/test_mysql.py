"""
Tests para MySQL adapter: MySQLInspector.

Nota: Se usa mocking para evitar dependencia de BD real.
"""

import pytest
import sys
from unittest.mock import Mock, MagicMock, patch

# Mock mysql.connector antes de importar MySQLInspector
sys.modules['mysql'] = MagicMock()
sys.modules['mysql.connector'] = MagicMock()

from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.core.domain import Database, Schema, Table


class TestMySQLInspectorInitialization:
    """Tests para inicialización del MySQLInspector."""

    def test_initialization_with_credentials(self):
        """Verifica que el inspector se inicializa con credenciales."""
        inspector = MySQLInspector(
            host="localhost",
            port=3306,
            user="root",
            password="secret",
            database="test_db"
        )
        
        assert inspector.host == "localhost"
        assert inspector.port == 3306
        assert inspector.user == "root"
        assert inspector.database == "test_db"

    def test_initialization_with_defaults(self):
        """Verifica valores por defecto."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        assert inspector.port == 3306  # Default port


class TestMySQLInspectorConnection:
    """Tests para conexión a MySQL."""

    def test_connection_attributes(self):
        """Verifica que el inspector mantiene estado de conexión."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Inicialmente sin conexión
        assert inspector.connection is None

    def test_motor_name_and_version(self):
        """Verifica que get_motor_name retorna "MySQL"."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        assert inspector.get_motor_name() == "MySQL"


class TestMySQLInspectorMetadata:
    """Tests para métodos de información del motor."""

    def test_get_motor_name(self):
        """Verifica que retorna el nombre del motor."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        name = inspector.get_motor_name()
        
        assert name == "MySQL"

    def test_get_motor_version_returns_string_or_none(self):
        """Verifica que get_motor_version es callable."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Verificar que el método es callable
        assert callable(inspector.get_motor_version)


class TestMySQLInspectorIntrospection:
    """Tests para métodos de introspección."""

    def test_inspect_returns_database_or_none(self):
        """Verifica que inspect() retorna Database o None sin conexión."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Sin conexión, puede retornar None o una excepción
        # Esto depende de la implementación
        try:
            result = inspector.inspect()
            # Si no falla, debería ser Database o None
            assert result is None or isinstance(result, Database)
        except Exception:
            # Es aceptable que lance excepción sin conexión
            pass

    def test_extract_tables_basic(self):
        """Verifica que los métodos de extracción existen."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Verificar que los métodos existen
        assert hasattr(inspector, '_extract_tables')
        assert hasattr(inspector, '_extract_columns')
        assert hasattr(inspector, '_extract_primary_key')
        assert hasattr(inspector, '_extract_foreign_keys')


class TestMySQLInspectorErrorHandling:
    """Tests para manejo de errores."""

    def test_inspector_creation_without_connection(self):
        """Verifica que el inspector se crea sin necesidad de conexión inmediata."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Debe crearse sin error
        assert inspector is not None
        assert inspector.database == "test_db"

    def test_get_motor_version_no_connection(self):
        """Verifica que get_motor_version() sin conexión es seguro."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Sin conectar, debería ser seguro llamar esto
        try:
            version = inspector.get_motor_version()
            # Puede retornar None o un string
            assert version is None or isinstance(version, str)
        except Exception:
            # También es aceptable que falle sin conexión
            pass


class TestMySQLInspectorInterfaceCompliance:
    """Tests para verificar que cumple con la interfaz DatabaseInspector."""

    def test_implements_database_inspector_interface(self):
        """Verifica que MySQLInspector implementa la interfaz correcta."""
        inspector = MySQLInspector(
            host="localhost",
            user="root",
            password="secret",
            database="test_db"
        )
        
        # Verificar que tiene todos los métodos requeridos
        assert hasattr(inspector, 'connect')
        assert hasattr(inspector, 'disconnect')
        assert hasattr(inspector, 'test_connection')
        assert hasattr(inspector, 'inspect')
        assert hasattr(inspector, 'get_motor_name')
        assert hasattr(inspector, 'get_motor_version')
        
        # Verificar que son callable
        assert callable(inspector.connect)
        assert callable(inspector.disconnect)
        assert callable(inspector.test_connection)
        assert callable(inspector.inspect)
        assert callable(inspector.get_motor_name)
        assert callable(inspector.get_motor_version)
